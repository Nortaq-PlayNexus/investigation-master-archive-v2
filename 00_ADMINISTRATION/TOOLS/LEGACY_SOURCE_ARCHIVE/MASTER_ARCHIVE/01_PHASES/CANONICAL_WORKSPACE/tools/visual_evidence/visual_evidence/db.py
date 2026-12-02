
from __future__ import annotations
import sqlite3, os, json
from typing import Any, Dict, Iterable, Optional

SCHEMA = r"""
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS sources (
  source_id TEXT PRIMARY KEY,
  original_filename TEXT,
  original_path TEXT,
  original_hash TEXT,
  file_size INTEGER,
  page_count INTEGER,
  notes TEXT,
  created_at TEXT
);
CREATE TABLE IF NOT EXISTS documents (
  document_id TEXT PRIMARY KEY,
  source_id TEXT,
  filename TEXT,
  path TEXT,
  hash TEXT,
  kind TEXT,
  metadata_json TEXT,
  created_at TEXT,
  FOREIGN KEY(source_id) REFERENCES sources(source_id)
);
CREATE TABLE IF NOT EXISTS pages (
  page_id TEXT PRIMARY KEY,
  document_id TEXT,
  page_number INTEGER,
  width REAL,
  height REAL,
  embedded_text_available INTEGER,
  embedded_image_available INTEGER,
  metadata_json TEXT,
  FOREIGN KEY(document_id) REFERENCES documents(document_id)
);
CREATE TABLE IF NOT EXISTS image_derivatives (
  derivative_id TEXT PRIMARY KEY,
  page_id TEXT,
  parent_path TEXT,
  parent_hash TEXT,
  derivative_path TEXT,
  derivative_hash TEXT,
  operation TEXT,
  parameters_json TEXT,
  tool TEXT,
  tool_version TEXT,
  created_at TEXT,
  FOREIGN KEY(page_id) REFERENCES pages(page_id)
);
CREATE TABLE IF NOT EXISTS OCR_runs (
  ocr_run_id TEXT PRIMARY KEY,
  page_id TEXT,
  engine TEXT,
  engine_version TEXT,
  language TEXT,
  parameters_json TEXT,
  status TEXT,
  warnings_json TEXT,
  created_at TEXT,
  FOREIGN KEY(page_id) REFERENCES pages(page_id)
);
CREATE TABLE IF NOT EXISTS OCR_results (
  ocr_result_id TEXT PRIMARY KEY,
  ocr_run_id TEXT,
  raw_text TEXT,
  mean_confidence REAL,
  word_count INTEGER,
  result_json TEXT,
  FOREIGN KEY(ocr_run_id) REFERENCES OCR_runs(ocr_run_id)
);
CREATE TABLE IF NOT EXISTS visual_regions (
  region_id TEXT PRIMARY KEY,
  page_id TEXT,
  region_type TEXT,
  bbox_json TEXT,
  confidence REAL,
  notes TEXT,
  detector TEXT,
  created_at TEXT,
  FOREIGN KEY(page_id) REFERENCES pages(page_id)
);
CREATE TABLE IF NOT EXISTS handwriting_transcriptions (
  transcription_id TEXT PRIMARY KEY,
  page_id TEXT,
  region_id TEXT,
  tentative_text TEXT,
  uncertainty_json TEXT,
  alternative_readings_json TEXT,
  status TEXT,
  engine TEXT,
  created_at TEXT,
  FOREIGN KEY(page_id) REFERENCES pages(page_id),
  FOREIGN KEY(region_id) REFERENCES visual_regions(region_id)
);
CREATE TABLE IF NOT EXISTS visual_observations (
  observation_id TEXT PRIMARY KEY,
  page_id TEXT,
  observation_type TEXT,
  observation TEXT,
  confidence REAL,
  uncertainty TEXT,
  evidence_ref_json TEXT,
  created_at TEXT,
  FOREIGN KEY(page_id) REFERENCES pages(page_id)
);
CREATE TABLE IF NOT EXISTS document_comparisons (
  comparison_id TEXT PRIMARY KEY,
  left_ref TEXT,
  right_ref TEXT,
  method TEXT,
  result_json TEXT,
  created_at TEXT
);
CREATE TABLE IF NOT EXISTS processing_events (
  event_id TEXT PRIMARY KEY,
  event_type TEXT,
  ref_type TEXT,
  ref_id TEXT,
  details_json TEXT,
  created_at TEXT
);
CREATE TABLE IF NOT EXISTS human_verifications (
  verification_id TEXT PRIMARY KEY,
  ref_type TEXT,
  ref_id TEXT,
  verifier TEXT,
  status TEXT,
  notes TEXT,
  created_at TEXT
);
CREATE TABLE IF NOT EXISTS uncertainty_flags (
  flag_id TEXT PRIMARY KEY,
  ref_type TEXT,
  ref_id TEXT,
  flag_type TEXT,
  severity TEXT,
  message TEXT,
  created_at TEXT
);
CREATE TABLE IF NOT EXISTS agent_requests (
  request_id TEXT PRIMARY KEY,
  agent TEXT,
  tool TEXT,
  args_json TEXT,
  status TEXT,
  created_at TEXT
);
CREATE TABLE IF NOT EXISTS tool_execution_logs (
  log_id TEXT PRIMARY KEY,
  request_id TEXT,
  tool TEXT,
  success INTEGER,
  response_json TEXT,
  error TEXT,
  created_at TEXT
);
"""

class EvidenceDB:
    def __init__(self, path: str):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.path = path
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)
        self.conn.commit()

    def close(self):
        self.conn.close()

    def execute(self, sql: str, params: Iterable[Any]=()):
        cur = self.conn.execute(sql, tuple(params))
        self.conn.commit()
        return cur

    def executemany(self, sql: str, seq):
        cur = self.conn.executemany(sql, seq)
        self.conn.commit()
        return cur

    def query(self, sql: str, params: Iterable[Any]=()):
        cur = self.conn.execute(sql, tuple(params))
        return [dict(r) for r in cur.fetchall()]

    def export_table_csv(self, table: str, out_path: str):
        import csv
        rows = self.query(f"SELECT * FROM {table}")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, 'w', newline='', encoding='utf-8') as f:
            if not rows:
                w = csv.writer(f); w.writerow(['empty'])
                return
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader(); w.writerows(rows)
