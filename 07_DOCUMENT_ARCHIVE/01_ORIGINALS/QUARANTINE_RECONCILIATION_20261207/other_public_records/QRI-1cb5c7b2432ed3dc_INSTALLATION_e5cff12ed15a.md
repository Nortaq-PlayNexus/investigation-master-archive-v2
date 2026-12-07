# Installation Guide — Meridian Intel v2.0.0

Meridian Intel runs locally on **Windows (10/11 x64)**, **Linux (x86_64 / ARM64)**, and **macOS (13+)** with **zero mandatory external API keys, cloud databases, or paid accounts**.

---

## Option 1: Standalone Executable (Zero Python Setup Required)

### Windows (`MeridianIntel.exe`)
1. Download `MeridianIntel-v2.0.0-windows-x64.zip` from GitHub Releases (or build locally via `.\scripts\build_windows.ps1`).
2. Extract the archive to any folder (for example `C:\Tools\MeridianIntel\`).
3. Double-click **`MeridianIntel.exe`**:
   - Meridian Intel automatically initializes its SQLite WAL database (`data\runtime\meridian.db`, or `%LOCALAPPDATA%\MeridianIntel` if placed inside a read-only `Program Files` directory).
   - Selects an available local port (`8080` by default) and opens a native desktop application window via Microsoft Edge / Chrome `--app` mode (or your default browser).
4. Optional CLI verification from PowerShell:
   ```powershell
   .\MeridianIntel.exe --smoke-test --db ":memory:"
   ```

### Linux (`MeridianIntel`)
1. Download or build `./dist/MeridianIntel` via `./scripts/build_linux.sh`.
2. Mark executable and launch:
   ```bash
   chmod +x ./MeridianIntel
   ./MeridianIntel --open-browser
   ```

---

## Option 2: Install from Source (Python 3.11 – 3.13)

### Prerequisites
- **Python 3.11, 3.12, or 3.13** (`python --version`)
- Built-in SQLite 3.38+ with FTS5 enabled (included by default in official Python installers on Windows, macOS, and Linux)

### Step-by-Step Setup

#### Linux / macOS
```bash
git clone https://github.com/meridian-intel/meridian-intel.git
cd meridian-intel

python3 -m venv .venv
source .venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

#### Windows (PowerShell)
```powershell
git clone https://github.com/meridian-intel/meridian-intel.git
cd meridian-intel

py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

### Verify Your Installation
Run the built-in self-diagnostic smoke test (initializes an in-memory SQLite WAL database, runs all 4 schema migrations, seeds the 6 default public sources, and validates JSON v2.0 & RSS 2.0 exports):

```bash
meridian-intel --smoke-test --db ":memory:"
```

Expected output:
```json
{"smoke_test": "PASSED", "app": "Meridian Intel", "version": "2.0.0", "sources_seeded": 6, "sqlite_healthy": true}
```

### Launch the Platform
```bash
# Start web & API server on http://0.0.0.0:8080
meridian-intel --host 0.0.0.0 --port 8080

# Or open a desktop/browser window automatically on launch
meridian-intel --open-browser
```

---

## Option 3: Developer & Packaging Dependencies

To run the full `pytest` suite, Headless Chromium Playwright browser E2E tests, and PyInstaller builds:

```bash
pip install -e ".[dev]"
playwright install chromium

# Run full test suite
pytest -v

# Build standalone executable for your OS
./scripts/build_linux.sh          # Linux
.\scripts\build_windows.ps1       # Windows PowerShell
```

---

## Offline / Air-Gapped Operation

- All UI stylesheets, icons, SVG charts, and world map vector paths are bundled locally inside `meridian/ui/static/` (**zero CDN calls**).
- All machine-learning features (TF-IDF classification, cosine similarity, KMeans clustering, IsolationForest outlier detection, extractive summarization, and hybrid RAG Q&A) run 100% locally via `scikit-learn` and SQLite FTS5 (**zero LLM API keys**).
- In air-gapped environments without internet access, disable external public feeds in **Source Management** (`#sources`) and ingest internal feeds or JSON bundles via `POST /api/v1/imports/records` (with `block_private_networks: false` in `config/meridian.yaml` if polling internal RFC1918 intranet feeds).
