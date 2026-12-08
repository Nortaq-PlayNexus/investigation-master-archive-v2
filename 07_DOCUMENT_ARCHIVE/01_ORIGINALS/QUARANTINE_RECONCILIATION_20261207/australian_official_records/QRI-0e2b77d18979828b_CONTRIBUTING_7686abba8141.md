# Contributing to Meridian Intel

Thank you for your interest in contributing to **Meridian Intel**! We welcome source connectors, validation rules, UI accessibility improvements, analytics methods, documentation fixes, and bug reports.

---

## 1. Core Engineering Principles

Every contribution must uphold Meridian Intel's non-negotiable engineering invariants:

1. **Zero Silent Data Loss:** Never drop malformed incoming records silently. Route invalid records to the Quarantine Vault with explicit check codes and human-readable explanations.
2. **Primary Source Integrity:** Never overwrite `original_content` with derived summaries or AI classifications. Derived and ML outputs must remain stored in dedicated fields and badged clearly in the UI.
3. **Epistemic Honesty:** Never fabricate geographic coordinates, metrics, or certainty. Distinguish observed SQLite measurements from statistical estimates (with confidence/prediction intervals) and local ML interpretations.
4. **Local-First & Zero Mandatory API Keys:** Core functionality must run completely offline/locally with free, open-source Python packages—never introduce mandatory paid SaaS or cloud LLM dependencies.
5. **Security by Default:** Parse XML exclusively via `defusedxml`, validate external URLs via `validate_external_url()`, sanitize untrusted HTML via `sanitize_untrusted_text()`, and parameterize all SQLite queries.

---

## 2. Development Workflow

1. Fork the repository and create a descriptive feature branch (`git checkout -b feat/noaa-space-weather-connector`).
2. Set up a virtual environment and install editable + dev dependencies:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   pip install -e ".[dev]"
   playwright install chromium
   ```
3. Write automated tests in `tests/` covering both normal operation and error/malformed-input edge cases.
4. Run the full verification suite before opening a Pull Request:
   ```bash
   meridian-intel --smoke-test --db ":memory:"
   pytest -v
   ```
5. Open a Pull Request completing all items in `.github/PULL_REQUEST_TEMPLATE.md`.

---

## 3. Code Style

- Target **Python 3.11+** with explicit type annotations (`from __future__ import annotations`).
- Keep subsystems decoupled: collectors belong in `meridian/collectors/`, schema checks in `meridian/validation/`, SQL queries in `meridian/storage/`, and API routes in `meridian/api/`.
- Frontend changes in `meridian/ui/static/` must work in both **Dark Operations Slate** and **Light Institutional Paper** themes without external CDN scripts or fonts.
