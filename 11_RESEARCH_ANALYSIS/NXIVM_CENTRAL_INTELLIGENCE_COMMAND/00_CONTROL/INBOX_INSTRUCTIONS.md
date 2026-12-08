# Research batch inbox instructions

For each manually pasted department report:

1. Create one UTF-8 text or Markdown file containing the complete original
   response and nothing else.
2. Keep the original filename outside the repository if it contains private
   data; the intake tool records it as metadata.
3. Use exactly one department code:
   - `NX-01` — Network Intelligence
   - `NX-02` — Legal and Government Intelligence
   - `NX-03` — Financial and Corporate Intelligence
   - `NX-04` — Historical and Archival Intelligence
4. Run `nxivm_research_intake.py ingest`.
5. Keep the generated raw batch, hash, report, recovery rows, and prompts
   together. Do not replace a prior batch with a corrected summary; submit a
   new batch and explain the correction.

The parser is deliberately conservative. It extracts candidate metadata for
review; it does not understand a name as a resolved person, a URL as an
authentic source, or a report statement as fact.
