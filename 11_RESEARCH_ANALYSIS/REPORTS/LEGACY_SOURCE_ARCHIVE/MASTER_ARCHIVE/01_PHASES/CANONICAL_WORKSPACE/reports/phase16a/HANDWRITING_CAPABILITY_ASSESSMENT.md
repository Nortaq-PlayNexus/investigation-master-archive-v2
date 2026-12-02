# Handwriting Capability Assessment (Phase 16A)

**Date:** 2026-11-16

## Current capability
- **Verified HTR/handwriting OCR engines:** none installed (EasyOCR/PaddleOCR missing; Tesseract binary missing). No dedicated handwriting model configured.
- **Implemented behavior:** `inspect_handwriting` and heuristic region detection (`detect_document_regions`) provide **uncertainty-bounded observations only** (candidate regions for handwriting/signature/annotation/stamp/table-like marks). They do **not** produce verified transcriptions and do **not** identify authors.
- **Distinctions enforced in design:** printed vs handwritten vs typed annotations vs stamps vs signatures vs unknown marks must be treated as uncertain without verified detection/transcription and human review.

## S017 (57 pages)
- Pages not visually inspected by human in-session. Some pages may contain handwriting/annotations/signatures/stamps, but this is **unknown/unverified** in current pass.
- Registers flag all pages as requiring human review; OCR/HTR not executed.

## Limitations
- Historical handwriting, degraded scans, overlapping marks, and signatures are high-uncertainty cases.
- Automated region detection is heuristic (OpenCV contours/lines/circles) and may produce false positives/negatives.
- A transcription cannot establish who wrote something; signature-like marks cannot be authenticated by this subsystem.

## Required for improvement (approval/manual steps)
- Evaluate/install suitable HTR/OCR models (e.g. TrOCR/ Kraken/Calamari or other local options) considering GTX 1080 8GB constraints.
- Capture per-region tentative text, uncertain characters, alternative readings, illegible spans, and coordinates.
- Mandatory human verification workflow for any handwriting/signature interpretation.
