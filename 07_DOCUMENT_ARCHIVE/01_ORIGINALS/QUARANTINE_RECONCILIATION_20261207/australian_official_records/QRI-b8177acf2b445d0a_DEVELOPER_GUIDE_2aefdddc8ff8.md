# Developer Guide — Meridian Intel v2.0.0

This guide covers repository layout, subsystem boundaries, extending Meridian Intel with custom connectors or validation rules, running tests, and building standalone executables.

---

## 1. Repository Layout & 9-Layer Subsystem Separation

```text
meridian-intel/
├── meridian/
│   ├── cli.py                 # Cross-platform CLI, server & Windows GUI launcher
│   ├── config.py              # Dataclass config, YAML/env loader & _MEIPASS paths
│   ├── security.py            # SSRF, XXE/HTML sanitization, CSV guard, HMAC-SHA256
│   ├── logging_setup.py       # Rotating file + console structured logging
│   ├── collectors/            # [1] Collection Layer (RSS/Atom, USGS, EONET, CISA, GitHub, JSON, Discovery)
│   ├── processing/            # [2] Processing Layer (Normalizer, Dual-Hash Diff, Enricher, Deduplicator)
│   ├── validation/            # [3] Validation Layer (v1/v2 Schemas, 15-Point Validator, Outgoing Gate)
│   ├── storage/               # [4] Storage Layer (Migrations 001–004, SQLite WAL + FTS5, Repository)
│   ├── monitoring/            # [5] Automation Layer (IngestionPipeline, Async MonitoringScheduler)
│   ├── analytics/             # [6] Analytics Layer (Observed vs Statistical Estimates vs ML Clusters)
│   ├── ai/                    # [7] Local AI Layer (TF-IDF + MultinomialNB, Extractive Summary, Cited Q&A)
│   ├── api/                   # [8] API & Reporting Layer (FastAPI /api/v1, Exporters, HMAC Webhooks)
│   └── ui/static/             # [9] UI Layer (Zero-CDN HTML/CSS/SVG/JS 10-screen Web App)
├── config/                    # Default public feeds & example YAML configuration
├── assets/branding/           # Vector logo, multi-size Windows .ico, PNG icon, social preview
├── packaging/                 # PyInstaller meridian_intel.spec & Windows version metadata
├── scripts/                   # Windows (.ps1/.bat), Linux (.sh), branding & screenshot scripts
├── tests/                     # Automated pytest + Playwright E2E test suite
└── docs/screenshots/          # Genuine Playwright-captured UI screenshots
```

Each subsystem communicates through plain Python dictionaries/dataclasses and explicit repository interfaces—no collector ever writes directly to SQLite, and no UI route bypasses the validation or repository layers.

---

## 2. Writing a Custom Source Connector

Every connector inherits from `SourceConnector` (`meridian/collectors/base.py`) and registers itself via `@register_connector`. Create `meridian/collectors/my_feed.py` and import it in `meridian/collectors/__init__.py`:

```python
from datetime import datetime, timezone
import json
from typing import Any

from meridian.collectors.base import FetchResult, SourceConnector, register_connector
from meridian.collectors.http_client import SafeHttpClient
from meridian.processing.normalizer import canonicalize_url, normalize_timestamp


@register_connector
class MyCustomConnector(SourceConnector):
    connector_type = "my_custom_feed"
    display_name = "My Custom Telemetry API"
    description = "Ingests structured alerts from custom JSON endpoint."

    async def collect(self, source: dict[str, Any], http: SafeHttpClient) -> FetchResult:
        resp = await http.get(
            source["url"],
            etag=source.get("etag", ""),
            last_modified=source.get("last_modified", ""),
        )
        if resp.not_modified:
            return FetchResult(status="not_modified", http_status=304)
        if resp.status_code >= 400:
            return FetchResult(status="error", http_status=resp.status_code, error_message=f"HTTP {resp.status_code}")

        data = json.loads(resp.text)
        now_iso = datetime.now(timezone.utc).isoformat()
        records = [
            {
                "source_id": int(source["id"]),
                "external_id": str(item["id"]),
                "record_type": "technical_bulletin",
                "category": source.get("category", "general"),
                "title": str(item["title"]),
                "canonical_url": canonicalize_url(item["url"]),
                "original_content": str(item["body"]),
                "published_at": normalize_timestamp(item.get("published")),
                "discovered_at": now_iso,
                "metadata": {"severity": item.get("severity")},
                "provenance": {"connector": self.connector_type, "source_url": source["url"], "fetched_at": now_iso},
            }
            for item in data.get("items", [])[: int(source.get("max_items", 25))]
        ]
        return FetchResult(
            status="ok",
            http_status=resp.status_code,
            records=records,
            etag=resp.headers.get("etag", ""),
            last_modified=resp.headers.get("last-modified", ""),
        )
```

Once registered, `my_custom_feed` automatically appears in `/api/v1/sources/connectors`, the **Add Custom Source** modal in `#sources`, dry-run connection testing, conditional polling, 15-point validation, Quarantine Vault routing, and FTS5 indexing.

---

## 3. Adding Database Migrations

Schema migrations live in `meridian/storage/migrations.py` inside the ordered `MIGRATIONS` tuple:
1. Append a new `Migration(version=5, name="...", sql="...")` entry. Never mutate previously released migrations `001`–`004` because `DatabaseManager.initialize()` verifies SHA-256 checksums of applied migrations in `schema_migrations`.
2. Add a test in `tests/test_database_and_fts5.py` verifying upgrade idempotency and `PRAGMA integrity_check`.

---

## 4. Running Tests & Capturing Screenshots

```bash
# Run full automated test suite (unit + integration + security + Playwright E2E)
pytest -v --durations=10

# Run unit & API tests without browser E2E
pytest -v -m "not browser"

# Regenerate branding assets
python3 scripts/generate_branding_assets.py

# Capture fresh UI screenshots against a running local instance on :8080
python3 scripts/capture_screenshots.py
```

---

## 5. Building Standalone Binaries

- **Windows (`MeridianIntel.exe`):** Run `.\scripts\build_windows.ps1` (or trigger `.github/workflows/build-windows.yml` in GitHub Actions). Uses `packaging/meridian_intel.spec`, embeds `assets/branding/icon.ico` and `packaging/windows_version_info.txt`, and executes `.\dist\MeridianIntel.exe --smoke-test --db ":memory:"` automatically.
- **Linux (`MeridianIntel`):** Run `./scripts/build_linux.sh`, which builds `dist/MeridianIntel` and verifies `./dist/MeridianIntel --smoke-test --db ":memory:"`.
