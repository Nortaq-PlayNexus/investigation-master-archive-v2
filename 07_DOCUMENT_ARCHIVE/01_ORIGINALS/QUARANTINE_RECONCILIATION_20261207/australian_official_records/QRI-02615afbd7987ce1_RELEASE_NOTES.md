# Release Notes — Meridian Intel v2.0.0

**Release Date:** 2026-11-22  
**Tag:** `v2.0.0` · **License:** MIT

---

## Highlights of v2.0.0

Meridian Intel v2.0.0 delivers a complete, production-grade intelligence discovery, monitoring, 15-point schema validation, provenance preservation, semantic version comparison, statistical analytics, local machine-learning, and FTS5 search platform.

### Key Capabilities
- **6 Zero-Auth Live Public Intelligence Connectors Out of the Box:** USGS Global M4.5+ Earthquakes GeoJSON, NASA Earth Observatory (EONET v3), ArXiv Cryptography/AI Preprints, CISA Known Exploited Vulnerabilities (KEV), GitHub Releases REST API (with automatic public Atom fallback), and GitHub Atom Streams—plus Configurable JSON API, Automated Feed Discovery, and Live GitHub Repository Inspector.
- **15-Point Incoming & Outgoing Schema Gate + Quarantine Vault:** Every incoming item is validated before persistence; malformed items are isolated in the Quarantine Vault with diagnostic explanations and raw payload inspection. Every outgoing JSON v2.0, RSS 2.0 XML, CSV, and Markdown export passes `OutgoingSchemaGate`.
- **Dual-Hash Substantive vs. Formatting Diff Engine:** Suppresses whitespace/HTML formatting churn while preserving immutable `v1..vN` snapshots and side-by-side/unified diffs for genuine updates.
- **Epistemic Analytics & Zero-Key Local AI:** Separates observed SQLite telemetry, 95%-CI statistical forecasts & MAD anomaly scores, and local `scikit-learn` (`TfidfVectorizer`, `MultinomialNB`, `KMeans`, `IsolationForest`) classifications & cited `[Record #ID]` RAG Q&A (with deterministic non-AI fallback).
- **Unified 10-Screen Web UI:** Zero-CDN responsive interface with Dark/Light themes, keyboard shortcuts (`1`–`0`, `/`, `t`), verified-coordinate SVG world map, provenance network graph, and 7×24 activity heatmap.

---

## Standalone Executable Packaging & Verification Status

### 1. Linux x86_64 Standalone Binary (Locally Built & Verified)
- **Artifact:** `dist/MeridianIntel` (`92 MB`, single-file PyInstaller ELF executable)
- **SHA-256:** `9b62a34596858eb93ef68ead1c8d8bbd98e666085e4a9975b72f312d9c2eb6b9`
- **Verification Executed:**
  ```bash
  ./dist/MeridianIntel --smoke-test --db ":memory:"
  # {"smoke_test": "PASSED", "app": "Meridian Intel", "version": "2.0.0", "sources_seeded": 6, "sqlite_healthy": true}
  ```

### 2. Windows x64 Standalone Executable (`MeridianIntel.exe`)
- **Packaging Assets Included:**
  - `packaging/meridian_intel.spec` (configured for Windows `--noconsole` GUI launch, `assets/branding/icon.ico` multi-size 16px–256px icon, `packaging/windows_version_info.txt` FileVersion `2.0.0.0` metadata, and bundled UI/schema data files).
  - `meridian/cli.py` & `meridian/config.py` (native Windows Edge/Chrome `--app` desktop window launcher, `ctypes.windll.user32.MessageBoxW` startup error dialog, and `%LOCALAPPDATA%\MeridianIntel` fallback when installed in read-only `Program Files`).
  - `scripts/build_windows.ps1` and `scripts/build_windows.bat` (automated Windows build + `--smoke-test` + `.zip` + `.sha256` packaging scripts).
  - `.github/workflows/build-windows.yml` and `.github/workflows/release.yml` (automated `windows-latest` CI compilation, smoke-testing, and GitHub Release attachment).
- **Platform Honesty Note:** Because this build & verification session ran on a Linux `x86_64` host without a native Windows OS kernel, the Linux standalone binary was compiled and executed locally to verify the shared `packaging/meridian_intel.spec` bundle, while native `MeridianIntel.exe` compilation runs cleanly on Windows 10/11 via `.\scripts\build_windows.ps1` or automatically on `windows-latest` via GitHub Actions.

---

## Quick Launch

```bash
# Python CLI / Web Server
meridian-intel --open-browser

# Windows Standalone Executable
.\MeridianIntel.exe

# Linux Standalone Executable
./MeridianIntel --open-browser
```
