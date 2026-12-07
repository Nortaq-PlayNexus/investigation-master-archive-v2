#!/usr/bin/env python3
"""Conservatively verify allowlisted official-source URLs from the intake state.

This step does not establish authenticity, authorship, legal effect, or the
truth of a record. It only checks whether a URL found during local extraction
is on an allowlisted official host and whether a bounded response contains the
already-extracted identifier. Restricted rows are never requested or emitted.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sqlite3
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


OFFICIAL_DOMAINS = (
    ".gov",
    ".gov.au",
    ".gov.uk",
    ".gov.ca",
    ".govt.nz",
    ".mil",
    "archives.gov",
    "cia.gov",
    "fbi.gov",
    "justice.gov",
    "nara.gov",
    "archives.gov.au",
    "naa.gov.au",
    "prov.vic.gov.au",
    "vic.gov.au",
    "parliament.vic.gov.au",
    "aph.gov.au",
    "royalcommission.gov.au",
    "doj.gov",
    "aaro.mil",
)
MAX_RESPONSE_BYTES = 2 * 1024 * 1024
URL_RE = re.compile(r"https?://[^\s<>\"']+", re.I)


def now_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def is_allowlisted(host: str) -> bool:
    host = host.casefold().rstrip(".")
    for domain in OFFICIAL_DOMAINS:
        domain = domain.casefold().lstrip(".")
        if host == domain or host.endswith("." + domain):
            return True
    return False


def normalise(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.casefold()).strip()


def identifiers(value: str) -> list[str]:
    return [
        item.strip()
        for item in value.split(";")
        if item.strip() and item.strip().casefold() != "unknown"
    ]


def redacted(row: sqlite3.Row) -> bool:
    return str(row["sensitivity_status"] or "").startswith(
        ("RESTRICTED", "SECURITY")
    )


def check_url(url: str, needles: list[str]) -> tuple[str, str, str, str]:
    try:
        parsed = urlsplit(url)
        host = (parsed.hostname or "").casefold()
        if parsed.scheme.casefold() != "https" or not is_allowlisted(host):
            return "URL_NOT_ALLOWLISTED", host or "UNKNOWN", "UNKNOWN", ""
        request = Request(
            url,
            headers={
                "User-Agent": "investigation-master-archive/official-source-check",
                "Range": f"bytes=0-{MAX_RESPONSE_BYTES - 1}",
                "Accept": "text/html,application/pdf,application/xml,text/plain,*/*",
            },
            method="GET",
        )
        with urlopen(request, timeout=30) as response:
            final_host = (urlsplit(response.geturl()).hostname or "").casefold()
            if not is_allowlisted(final_host):
                return "REDIRECTED_TO_NON_OFFICIAL_HOST", final_host, str(response.status), ""
            body = response.read(MAX_RESPONSE_BYTES)
            content_type = response.headers.get("Content-Type", "")
            charset_match = re.search(r"charset=([^\s;]+)", content_type, re.I)
            encoding = charset_match.group(1) if charset_match else "utf-8"
            try:
                text = body.decode(encoding, errors="replace")
            except LookupError:
                text = body.decode("utf-8", errors="replace")
            haystack = normalise(text)
            matched = [needle for needle in needles if normalise(needle) in haystack]
            status = (
                "OFFICIAL_ENDPOINT_REACHABLE_IDENTIFIER_MATCH"
                if matched
                else "OFFICIAL_ENDPOINT_REACHABLE_IDENTIFIER_NOT_FOUND"
            )
            return status, final_host, str(response.status), ";".join(matched)
    except HTTPError as exc:
        error_host = (urlsplit(str(getattr(exc, "url", ""))).hostname or "").casefold()
        return "OFFICIAL_ENDPOINT_HTTP_ERROR", error_host, str(exc.code), ""
    except (URLError, TimeoutError, OSError) as exc:
        return "OFFICIAL_ENDPOINT_UNREACHABLE", "", "ERROR", type(exc).__name__
    except Exception as exc:  # keep one bad URL from stopping the batch
        return "OFFICIAL_ENDPOINT_ERROR", "", "ERROR", type(exc).__name__


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--state-db", required=True, type=Path)
    parser.add_argument("--report-dir", required=True, type=Path)
    args = parser.parse_args()
    connection = sqlite3.connect(args.state_db)
    connection.row_factory = sqlite3.Row
    rows = connection.execute(
        "SELECT intake_item_id,source_relative_path,original_filename,"
        "official_identifier,issuing_agency,source_url,sensitivity_status,"
        "existing_canonical_match,official_verification_status "
        "FROM files WHERE sensitivity_status NOT LIKE 'RESTRICTED%' "
        "AND sensitivity_status NOT LIKE 'SECURITY%' ORDER BY source_relative_path"
    ).fetchall()
    output: list[dict[str, str]] = []
    for row in rows:
        raw_url = str(row["source_url"] or "")
        urls = []
        if raw_url not in {"", "UNKNOWN"}:
            for candidate_url in URL_RE.findall(raw_url):
                candidate_host = (urlsplit(candidate_url).hostname or "").casefold()
                if is_allowlisted(candidate_host):
                    urls.append(candidate_url)
        row_ids = identifiers(str(row["official_identifier"] or ""))
        if not urls:
            if row["official_verification_status"] != (
                "OFFICIAL_DOMAIN_OR_IDENTIFIER_LOCAL_REVIEW"
            ) and row["existing_canonical_match"] != "EXACT_CANONICAL_HASH_MATCH":
                continue
            status = (
                "CANONICAL_HASH_MATCH"
                if row["existing_canonical_match"] == "EXACT_CANONICAL_HASH_MATCH"
                else "LOCAL_IDENTIFIER_ONLY_NO_URL"
                if row["official_verification_status"]
                == "OFFICIAL_DOMAIN_OR_IDENTIFIER_LOCAL_REVIEW"
                else "NOT_AN_OFFICIAL_CANDIDATE"
            )
            output.append(
                {
                    "intake_item_id": row["intake_item_id"],
                    "source_relative_path": row["source_relative_path"],
                    "original_filename": row["original_filename"],
                    "official_identifier": row["official_identifier"],
                    "issuing_agency": row["issuing_agency"],
                    "source_url": "UNKNOWN",
                    "verification_status": status,
                    "http_host": "UNKNOWN",
                    "http_status": "UNKNOWN",
                    "matched_identifier": "",
                    "checked_utc": now_utc(),
                    "notes": (
                        "No URL was extracted; local identifier/context review is not "
                        "external official-record verification."
                    ),
                }
            )
            continue
        for url in urls[:10]:
            status, host, http_status, matched = check_url(url, row_ids)
            output.append(
                {
                    "intake_item_id": row["intake_item_id"],
                    "source_relative_path": row["source_relative_path"],
                    "original_filename": row["original_filename"],
                    "official_identifier": row["official_identifier"],
                    "issuing_agency": row["issuing_agency"],
                    "source_url": url,
                    "verification_status": status,
                    "http_host": host,
                    "http_status": http_status,
                    "matched_identifier": matched,
                    "checked_utc": now_utc(),
                    "notes": (
                        "Endpoint/identifier check only; authenticity, authorship, "
                        "legal effect, and substantive truth remain unestablished."
                    ),
                }
            )
            if status == "OFFICIAL_ENDPOINT_REACHABLE_IDENTIFIER_MATCH":
                connection.execute(
                    "UPDATE files SET official_verification_status=? WHERE intake_item_id=?",
                    (status, row["intake_item_id"]),
                )
                break
    connection.commit()
    args.report_dir.mkdir(parents=True, exist_ok=True)
    csv_path = args.report_dir / "QUARANTINE_OFFICIAL_SOURCE_VERIFICATION.csv"
    fields = [
        "intake_item_id",
        "source_relative_path",
        "original_filename",
        "official_identifier",
        "issuing_agency",
        "source_url",
        "verification_status",
        "http_host",
        "http_status",
        "matched_identifier",
        "checked_utc",
        "notes",
    ]
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        def csv_value(value: object) -> str:
            text = str(value or "")
            text = re.sub(r"[ \t]+(?=\r?\n)", "", text)
            return text.rstrip()
        writer.writerows({
            field: csv_value(row.get(field, ""))
            for field in fields
        } for row in output)
    counts: dict[str, int] = {}
    for row in output:
        counts[row["verification_status"]] = counts.get(row["verification_status"], 0) + 1
    markdown = [
        "# Official-source verification",
        "",
        f"- Generated UTC: `{now_utc()}`",
        f"- State database: `{args.state_db}`",
        f"- Rows checked: **{len(output):,}**",
        "",
        "This is a bounded endpoint/identifier check only. It does not establish "
        "authenticity, authorship, legal effect, publication status, or substantive truth. "
        "Restricted and security-sensitive rows were not requested or emitted.",
        "",
        "| Verification status | Count |",
        "|---|---:|",
    ]
    markdown.extend(f"| `{key}` | {value:,} |" for key, value in sorted(counts.items()))
    (args.report_dir / "QUARANTINE_OFFICIAL_SOURCE_VERIFICATION.md").write_text(
        "\n".join(markdown) + "\n", encoding="utf-8"
    )
    print(json.dumps({"rows": len(output), "counts": counts}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
