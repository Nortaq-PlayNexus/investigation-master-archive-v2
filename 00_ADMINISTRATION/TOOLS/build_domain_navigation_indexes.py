"""Build provisional domain navigation indexes from reconciled migrations.

The indexes are additive navigation aids. They do not copy source files,
allocate canonical document/entity IDs, merge identities, or change evidence
classifications. A source file can appear in more than one navigation index
when its path or file type is relevant to more than one workstream.
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


SCRIPT_ROOT = Path(__file__).resolve().parents[2]
INVENTORY_PATH = SCRIPT_ROOT / "MASTER_ARCHIVE_INVENTORY.json"
MANIFEST_DIR = SCRIPT_ROOT / "13_ACQUISITION_LOGS" / "PROVENANCE"
COVERAGE_PATH = (
    SCRIPT_ROOT
    / "01_MASTER_INDEX"
    / "INDEXES"
    / "ARCHIVE_MIGRATION_COVERAGE.csv"
)
SUPPLEMENTAL_INVENTORY_GLOB = "WHOLE_PC_*_INVENTORY.csv"
PRESERVED_SUPPLEMENTAL_COVERAGE_PATH = (
    SCRIPT_ROOT
    / "13_ACQUISITION_LOGS"
    / "PROVENANCE"
    / "SUPPLEMENTAL_MIGRATION_COVERAGE.csv"
)
VERIFIED_STATUSES = {
    "copied-and-hash-verified",
    "already-present-same-hash",
    "acquired-hash-verified",
}
MANIFEST_FIELDS = [
    "migration_id",
    "batch",
    "source_inventory_id",
    "source_relative_path",
    "source_absolute_path",
    "destination_relative_path",
    "operation",
    "status",
    "reason",
    "source_sha256",
    "destination_sha256",
    "source_size_bytes",
    "destination_size_bytes",
    "source_lfs_tracked",
    "source_lfs_pointer",
    "recorded_utc",
]
NAVIGATION_FIELDS = [
    "routing_domain",
    "routing_bucket",
    "routing_status",
    "source_inventory_id",
    "source_relative_path",
    "canonical_destination_relative_path",
    "archive_layer",
    "file_name",
    "extension",
    "file_type",
    "source_sha256",
    "source_size_bytes",
    "destination_sha256",
    "destination_size_bytes",
    "source_lfs_tracked",
    "source_lfs_pointer",
    "duplicate_group",
    "provisional_match_tokens",
    "provenance_batches",
]
COVERAGE_FIELDS = [
    "source_inventory_id",
    "source_relative_path",
    "file_name",
    "extension",
    "file_type",
    "archive_layer",
    "source_sha256",
    "declared_size_bytes",
    "source_lfs_tracked",
    "source_lfs_pointer",
    "duplicate_group",
    "selected_batch",
    "migration_status",
    "migration_reason",
    "canonical_destination_relative_path",
    "destination_sha256",
    "destination_size_bytes",
    "hash_reconciled",
    "coverage_state",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def existing_coverage_order() -> list[str]:
    """Return the prior generated order so regeneration is append-stable."""

    if not COVERAGE_PATH.is_file():
        return []
    return [
        row["source_inventory_id"]
        for row in read_csv(COVERAGE_PATH)
    ]


def supplemental_record(row: dict[str, str]) -> dict[str, object]:
    """Normalise a reviewed supplemental inventory row to repository shape."""

    return {
        "inventory_id": row["source_inventory_id"],
        "repository_relative_path": row["source_relative_path"],
        "absolute_path": row.get("source_absolute_path", ""),
        "file_name": row["file_name"],
        "extension": row["extension"],
        "file_type": row["file_type"],
        "archive_layer": row["archive_layer"],
        "size_bytes": row["size_bytes"],
        "sha256": row["sha256"],
        "lfs_tracked": row.get("source_lfs_tracked", "False"),
        "lfs_pointer": row.get("source_lfs_pointer", "False"),
        "duplicate_group": row.get("duplicate_group", ""),
        "selection_status": row.get("selection_status", ""),
        "selection_reason": row.get("selection_reason", ""),
    }


def load_preserved_supplemental_coverage() -> tuple[
    dict[str, dict[str, object]],
    dict[str, dict[str, str]],
    dict[str, list[str]],
]:
    """Load reviewed acquisitions that predate the generic migration manifest."""

    if not PRESERVED_SUPPLEMENTAL_COVERAGE_PATH.is_file():
        return {}, {}, {}
    records: dict[str, dict[str, object]] = {}
    migrations: dict[str, dict[str, str]] = {}
    provenance: dict[str, list[str]] = {}
    for row in read_csv(PRESERVED_SUPPLEMENTAL_COVERAGE_PATH):
        inventory_id = row["source_inventory_id"]
        records[inventory_id] = supplemental_record(
            {
                "source_inventory_id": inventory_id,
                "source_relative_path": row["source_relative_path"],
                "source_absolute_path": "",
                "file_name": row["file_name"],
                "extension": row["extension"],
                "file_type": row["file_type"],
                "archive_layer": row["archive_layer"],
                "size_bytes": row["declared_size_bytes"],
                "sha256": row["source_sha256"],
                "source_lfs_tracked": row["source_lfs_tracked"],
                "source_lfs_pointer": row["source_lfs_pointer"],
                "duplicate_group": row["duplicate_group"],
            }
        )
        migrations[inventory_id] = {
            "batch": row["selected_batch"],
            "status": row["migration_status"],
            "source_inventory_id": inventory_id,
            "source_relative_path": row["source_relative_path"],
            "destination_relative_path": row[
                "canonical_destination_relative_path"
            ],
            "destination_sha256": row["destination_sha256"],
            "destination_size_bytes": row["destination_size_bytes"],
            "reason": row["migration_reason"],
            "recorded_utc": "PRESERVED",
        }
        provenance[inventory_id] = [row["selected_batch"]]
    return records, migrations, provenance


def load_inventory_records() -> tuple[
    dict[str, dict[str, object]],
    dict[str, dict[str, str]],
    dict[str, list[str]],
]:
    inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
    records = {
        str(record["inventory_id"]): record for record in inventory["records"]
    }
    preserved_records, preserved_migrations, preserved_provenance = (
        load_preserved_supplemental_coverage()
    )
    for inventory_id, record in preserved_records.items():
        if inventory_id in records:
            raise RuntimeError(
                f"duplicate inventory ID across inventory inputs: {inventory_id}"
            )
        records[inventory_id] = record
    for path in sorted(MANIFEST_DIR.glob(SUPPLEMENTAL_INVENTORY_GLOB)):
        for row in read_csv(path):
            inventory_id = row["source_inventory_id"]
            if inventory_id in records:
                raise RuntimeError(
                    f"duplicate inventory ID across inventory inputs: {inventory_id}"
                )
            records[inventory_id] = supplemental_record(row)
    return records, preserved_migrations, preserved_provenance


def write_csv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def normalise_text(record: dict[str, object]) -> str:
    return (
        f"{record.get('repository_relative_path', '')} "
        f"{record.get('file_name', '')}"
    ).lower().replace("\\", "/")


def matches(text: str, markers: tuple[str, ...]) -> list[str]:
    return [marker for marker in markers if marker in text]


LEGAL_MARKERS = (
    "court",
    "legal",
    "judgment",
    "judgement",
    "proceed",
    "filing",
    "pleading",
    "case",
    "vsc",
    "scv",
    "austlii",
    "extradition",
    "settlement",
    "registrar",
    "criminal",
    "prosecution",
    "police",
    "trial",
    "opinion",
    "order",
    "welfare_fraud",
    "charge",
    "inquest",
    "coroner",
    "coronial",
    "affidavit",
)

GOVERNMENT_MARKERS = (
    "government",
    "govinfo",
    "foi",
    "foia",
    "public_record",
    "public_records",
    "prov.vic",
    "prov_",
    "/prov/",
    "acnc",
    "parliament",
    "regulator",
    "regulatory",
    "charity_register",
    "financial_statement",
    "annual_statement",
    "governance",
    "official",
    "department",
    "governor",
    "council",
    "state_department",
    "state_archive",
    "victorianreports",
    "trove",
    "archives",
    "archival",
)

MEDIA_MARKERS = (
    "press",
    "news",
    "journal",
    "trove",
    "bbc",
    "abc",
    "herald",
    "article",
    "newspaper",
    "podcast",
    "episode",
    "radio",
    "media",
    "presskit",
    "transcript",
    "screenshot",
    "capture",
    "rendered",
    "thumbnail",
    "contact_sheet",
)

RESEARCH_MARKERS = (
    "research",
    "report",
    "analysis",
    "chronology",
    "timeline",
    "finding",
    "gap",
    "summary",
    "audit",
    "note",
    "priority",
    "lead",
    "queue",
    "reconstruction",
    "investigation",
    "validation",
    "contradiction",
    "crossref",
    "cross_ref",
)


def legal_bucket(text: str) -> tuple[str, list[str]] | None:
    found = matches(text, LEGAL_MARKERS)
    if not found:
        return None
    if any(marker in text for marker in ("inquest", "coroner", "coronial")):
        return "INQUESTS", found
    if any(
        marker in text
        for marker in ("judgment", "judgement", "opinion", "decision")
    ):
        return "JUDGMENTS", found
    if any(
        marker in text
        for marker in ("filing", "pleading", "affidavit", "settlement", "notice")
    ):
        return "FILINGS", found
    return "COURT_PROCEEDINGS", found


def government_bucket(text: str) -> tuple[str, list[str]] | None:
    found = matches(text, GOVERNMENT_MARKERS)
    if not found:
        return None
    if any(marker in text for marker in ("foi", "foia", "freedom_of_information")):
        return "FOI", found
    if any(
        marker in text
        for marker in ("charity_register", "register", "registry", "abn", "abr")
    ):
        return "REGISTERS", found
    if any(
        marker in text
        for marker in (
            "acnc",
            "regulator",
            "regulatory",
            "charity_register",
            "financial_statement",
            "annual_statement",
            "governance",
            "official",
            "department",
        )
    ):
        return "REGULATORY", found
    return "ARCHIVES", found


def media_bucket(record: dict[str, object], text: str) -> tuple[str, list[str]] | None:
    extension = str(record.get("extension", "")).lower()
    file_type = str(record.get("file_type", ""))
    found = matches(text, MEDIA_MARKERS)
    is_image = file_type == "image" or extension in {
        ".png",
        ".jpg",
        ".jpeg",
        ".tif",
        ".tiff",
        ".webp",
        ".gif",
        ".bmp",
    }
    is_audio = extension in {".mp3", ".wav", ".ogg", ".m4a", ".flac"}
    is_video = extension in {".mp4", ".mov", ".avi", ".mkv", ".webm"}
    if is_audio:
        return "AUDIO", found or [extension]
    if is_video:
        return "VIDEO", found or [extension]
    if is_image:
        if any(marker in text for marker in ("capture", "screenshot", "rendered", "thumbnail", "contact_sheet")):
            return "CAPTURES", found or [extension]
        return "IMAGES", found or [extension]
    if found:
        return "CAPTURES", found
    return None


def research_match(record: dict[str, object], text: str) -> tuple[str, list[str]] | None:
    found = matches(text, RESEARCH_MARKERS)
    if str(record.get("archive_layer")) == "derived-research-or-report":
        return "REPORTS_AND_ANALYSIS", found or ["archive_layer:derived-research-or-report"]
    if found:
        return "RESEARCH_REGISTERS_AND_NOTES", found
    return None


def select_manifest_rows(
    manifests: list[dict[str, str]],
) -> tuple[dict[str, dict[str, str]], dict[str, list[str]]]:
    grouped: defaultdict[str, list[dict[str, str]]] = defaultdict(list)
    for row in manifests:
        grouped[row["source_inventory_id"]].append(row)

    selected: dict[str, dict[str, str]] = {}
    provenance: dict[str, list[str]] = {}
    for source_id, rows in grouped.items():
        provenance[source_id] = sorted({row["batch"] for row in rows})
        selected[source_id] = max(
            rows,
            key=lambda row: (
                row["status"] in VERIFIED_STATUSES,
                bool(row["destination_relative_path"]),
                row["recorded_utc"],
                row["batch"],
            ),
        )
    return selected, provenance


def coverage_state(
    row: dict[str, str],
    record: dict[str, object] | None = None,
) -> tuple[str, str]:
    status = row.get("status", "")
    reason = row.get("reason", "")
    destination = row.get("destination_relative_path", "")
    if status in VERIFIED_STATUSES and destination:
        return "verified-copy", "destination hash matches source hash"
    if "represented" in reason:
        return "represented-by-existing-archive-output", reason
    if status == "deferred-review":
        return "deferred-review", reason
    if status == "deferred-lfs-hydration":
        return "deferred-lfs-hydration", reason
    if "generated" in reason or "backup" in reason:
        return "excluded-generated-or-backup", reason
    if status:
        return status, reason
    if record:
        selection_status = str(record.get("selection_status", ""))
        selection_reason = str(record.get("selection_reason", ""))
        if selection_status == "deferred-review":
            return "deferred-review", selection_reason
        if selection_status == "excluded-generated-or-backup":
            return "excluded-generated-or-backup", selection_reason
    return "unrecorded", "no migration manifest row selected"


def navigation_row(
    record: dict[str, object],
    migration: dict[str, str],
    domain: str,
    bucket: str,
    found: list[str],
    batches: list[str],
) -> dict[str, object]:
    return {
        "routing_domain": domain,
        "routing_bucket": bucket,
        "routing_status": "PROVISIONAL_ROUTING_CANDIDATE",
        "source_inventory_id": record["inventory_id"],
        "source_relative_path": record["repository_relative_path"],
        "canonical_destination_relative_path": migration["destination_relative_path"],
        "archive_layer": record["archive_layer"],
        "file_name": record["file_name"],
        "extension": record["extension"],
        "file_type": record["file_type"],
        "source_sha256": record["sha256"],
        "source_size_bytes": record["size_bytes"],
        "destination_sha256": migration["destination_sha256"],
        "destination_size_bytes": migration["destination_size_bytes"],
        "source_lfs_tracked": record["lfs_tracked"],
        "source_lfs_pointer": record["lfs_pointer"],
        "duplicate_group": record["duplicate_group"],
        "provisional_match_tokens": ";".join(found),
        "provenance_batches": ";".join(batches),
    }


def main() -> int:
    (
        inventory_records,
        preserved_migrations,
        preserved_provenance,
    ) = load_inventory_records()
    manifest_rows: list[dict[str, str]] = []
    for path in sorted(MANIFEST_DIR.glob("*_MIGRATION_MANIFEST.csv")):
        manifest_rows.extend(read_csv(path))
    selected, provenance = select_manifest_rows(manifest_rows)
    for inventory_id, migration in preserved_migrations.items():
        selected.setdefault(inventory_id, migration)
        provenance.setdefault(
            inventory_id,
            preserved_provenance.get(inventory_id, []),
        )

    coverage_rows: list[dict[str, object]] = []
    domains: defaultdict[str, list[dict[str, object]]] = defaultdict(list)
    # Preserve the established Phase 1/supplemental row order.  New
    # supplemental inventories are appended after the existing inputs, so
    # regeneration does not reorder legacy coverage rows.
    prior_order = existing_coverage_order()
    prior_ids = set(prior_order)
    ordered_inventory_ids = [
        source_id for source_id in prior_order if source_id in inventory_records
    ]
    ordered_inventory_ids.extend(
        source_id
        for source_id in inventory_records
        if source_id not in prior_ids
    )
    for source_id in ordered_inventory_ids:
        record = inventory_records[source_id]
        migration = selected.get(source_id, {})
        state, state_reason = coverage_state(migration, record)
        source_hash = str(record["sha256"])
        destination_hash = migration.get("destination_sha256", "")
        hash_reconciled = (
            "true"
            if destination_hash and destination_hash == source_hash
            else "false"
        )
        migration_reason = (
            migration.get("reason", "")
            if source_id in preserved_migrations
            else state_reason
        ) or state_reason
        coverage_rows.append(
            {
                "source_inventory_id": source_id,
                "source_relative_path": record["repository_relative_path"],
                "file_name": record["file_name"],
                "extension": record["extension"],
                "file_type": record["file_type"],
                "archive_layer": record["archive_layer"],
                "source_sha256": source_hash,
                "declared_size_bytes": record["size_bytes"],
                "source_lfs_tracked": record["lfs_tracked"],
                "source_lfs_pointer": record["lfs_pointer"],
                "duplicate_group": record["duplicate_group"],
                "selected_batch": migration.get("batch", ""),
                "migration_status": migration.get("status", state),
                "migration_reason": migration_reason,
                "canonical_destination_relative_path": migration.get(
                    "destination_relative_path", ""
                ),
                "destination_sha256": destination_hash,
                "destination_size_bytes": migration.get(
                    "destination_size_bytes", ""
                ),
                "hash_reconciled": hash_reconciled,
                "coverage_state": state,
            }
        )
        if state != "verified-copy":
            continue
        text = normalise_text(record)
        batches = provenance.get(source_id, [])
        legal = legal_bucket(text)
        if legal:
            bucket, found = legal
            domains[f"LEGAL/{bucket}"].append(
                navigation_row(record, migration, "LEGAL", bucket, found, batches)
            )
        government = government_bucket(text)
        if government:
            bucket, found = government
            domains[f"GOVERNMENT/{bucket}"].append(
                navigation_row(
                    record, migration, "GOVERNMENT", bucket, found, batches
                )
            )
        media = media_bucket(record, text)
        if media:
            bucket, found = media
            domains[f"MEDIA/{bucket}"].append(
                navigation_row(record, migration, "MEDIA", bucket, found, batches)
            )
        research = research_match(record, text)
        if research:
            bucket, found = research
            domains[f"RESEARCH/{bucket}"].append(
                navigation_row(record, migration, "RESEARCH", bucket, found, batches)
            )

    write_csv(
        COVERAGE_PATH,
        COVERAGE_FIELDS,
        coverage_rows,
    )

    destination_map = {
        "LEGAL/COURT_PROCEEDINGS": "08_LEGAL_RECORDS/COURT_PROCEEDINGS/LEGAL_DOCUMENT_NAVIGATION.csv",
        "LEGAL/FILINGS": "08_LEGAL_RECORDS/FILINGS/FILING_AND_NOTICE_NAVIGATION.csv",
        "LEGAL/INQUESTS": "08_LEGAL_RECORDS/INQUESTS/INQUEST_NAVIGATION.csv",
        "LEGAL/JUDGMENTS": "08_LEGAL_RECORDS/JUDGMENTS/JUDGMENT_NAVIGATION.csv",
        "GOVERNMENT/ARCHIVES": "09_GOVERNMENT_RECORDS/ARCHIVES/GOVERNMENT_ARCHIVAL_NAVIGATION.csv",
        "GOVERNMENT/FOI": "09_GOVERNMENT_RECORDS/FOI/FOI_NAVIGATION.csv",
        "GOVERNMENT/REGISTERS": "09_GOVERNMENT_RECORDS/REGISTERS/GOVERNMENT_REGISTER_NAVIGATION.csv",
        "GOVERNMENT/REGULATORY": "09_GOVERNMENT_RECORDS/REGULATORY/REGULATORY_NAVIGATION.csv",
        "MEDIA/AUDIO": "10_MEDIA_ARCHIVE/AUDIO/MEDIA_AUDIO_NAVIGATION.csv",
        "MEDIA/CAPTURES": "10_MEDIA_ARCHIVE/CAPTURES/MEDIA_CAPTURE_NAVIGATION.csv",
        "MEDIA/IMAGES": "10_MEDIA_ARCHIVE/IMAGES/MEDIA_IMAGE_NAVIGATION.csv",
        "MEDIA/VIDEO": "10_MEDIA_ARCHIVE/VIDEO/MEDIA_VIDEO_NAVIGATION.csv",
        "RESEARCH/REPORTS_AND_ANALYSIS": "11_RESEARCH_ANALYSIS/INDEXES/RESEARCH_REPORT_NAVIGATION.csv",
        "RESEARCH/RESEARCH_REGISTERS_AND_NOTES": "11_RESEARCH_ANALYSIS/INDEXES/RESEARCH_REGISTER_NAVIGATION.csv",
    }
    for key, relative_path in destination_map.items():
        write_csv(
            SCRIPT_ROOT / relative_path,
            NAVIGATION_FIELDS,
            sorted(
                domains.get(key, []),
                key=lambda row: (
                    str(row["source_relative_path"]),
                    str(row["source_inventory_id"]),
                ),
            ),
        )

    summary_rows: list[dict[str, object]] = []
    for key, relative_path in destination_map.items():
        rows = domains.get(key, [])
        summary_rows.append(
            {
                "navigation_key": key,
                "navigation_index": relative_path,
                "records": len(rows),
                "declared_bytes": sum(
                    int(row["source_size_bytes"] or 0) for row in rows
                ),
                "hash_reconciled_records": sum(
                    1
                    for row in rows
                    if row["source_sha256"] == row["destination_sha256"]
                ),
                "routing_status": "PROVISIONAL_ROUTING_CANDIDATE",
            }
        )
    write_csv(
        SCRIPT_ROOT / "01_MASTER_INDEX" / "INDEXES" / "DOMAIN_NAVIGATION_SUMMARY.csv",
        [
            "navigation_key",
            "navigation_index",
            "records",
            "declared_bytes",
            "hash_reconciled_records",
            "routing_status",
        ],
        summary_rows,
    )

    counts = Counter(row["coverage_state"] for row in coverage_rows)
    hash_count = sum(row["hash_reconciled"] == "true" for row in coverage_rows)
    generated = datetime.now(timezone.utc).isoformat()
    report_lines = [
        "# Archive migration coverage and domain navigation",
        "",
        f"- **Generated UTC:** `{generated}`",
        "- **Inputs:** `MASTER_ARCHIVE_INVENTORY.json`, reviewed supplemental inventories under `13_ACQUISITION_LOGS/PROVENANCE/`, and all migration manifests under that directory",
        "- **Operation:** generated indexes only; no source file was copied, moved, renamed, or overwritten",
        "",
        "## Coverage",
        "",
        "| Coverage state | Records |",
        "|---|---:|",
    ]
    for state, count in sorted(counts.items()):
        report_lines.append(f"| `{state}` | {count:,} |")
    report_lines.extend(
        [
            f"| **Inventory rows** | **{len(coverage_rows):,}** |",
            "",
            f"Hash-reconciled copied records: **{hash_count:,}**.",
            "The coverage CSV keeps source paths, declared sizes, hashes, LFS state,",
            "selected migration status, and canonical destination paths. It is a",
            "navigation and audit output, not a canonical document register.",
            "",
            "## Domain navigation",
            "",
            "Each domain index points to a canonical destination under",
            "`07_DOCUMENT_ARCHIVE/01_ORIGINALS/` or the appropriate derived/index",
            "layer. Originals are not duplicated into legal, government, media, or",
            "research folders.",
            "",
            "Routing is based only on provisional path, filename, file-type, and",
            "existing archive-layer signals. `PROVISIONAL_ROUTING_CANDIDATE` does",
            "not establish document type, provenance, legal effect, identity, or",
            "evidence classification. Human review can refine a route without",
            "altering the original migration record.",
            "",
            "| Navigation index | Records |",
            "|---|---:|",
        ]
    )
    for row in summary_rows:
        report_lines.append(
            f"| `{row['navigation_index']}` | {int(row['records']):,} |"
        )
    report_lines.extend(
        [
            "",
            "Source inventory IDs in these indexes remain inventory references.",
            "The separate mechanical source/document pass provides stable `S` and",
            "`D` crosswalks in `01_MASTER_INDEX/REGISTERS/`; allocation of `EV`, person,",
            "organisation, location, relationship, claim, case, or event IDs remains",
            "gated by substantive archive review and reconciliation.",
            "",
        ]
    )
    report_path = (
        SCRIPT_ROOT
        / "14_AUDITS_VALIDATION"
        / "RECONCILIATION"
        / "ARCHIVE_MIGRATION_COVERAGE.md"
    )
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(report_lines), encoding="utf-8")
    print(f"Inventory rows: {len(coverage_rows):,}")
    print(f"Coverage: {dict(counts)}")
    print(f"Hash-reconciled: {hash_count:,}")
    for key in sorted(destination_map):
        print(f"{key}: {len(domains.get(key, [])):,}")
    print(f"Wrote {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
