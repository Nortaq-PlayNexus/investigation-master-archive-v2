# Technical Debt

Ordered by impact. Items marked **blocked** cannot be addressed in this environment.

## High
1. **No UI/E2E tests.** Canvas input, real SpeechSynthesis behaviour and responsive layouts are only exercised by
   headless simulations that stub the DOM. *Blocked: no browser automation available.*
2. **Cloud availability is outside our control.** Mitigated by the in-browser engine + honest status, not solved.
3. **`engine.ts` is large (~2.2k lines)** and mixes arena simulation, conversation scheduling and rendering. A
   split into `arena/`, `conversation/` and `render/` modules would improve testability. Risk: high churn.

## Medium
4. **Repetition guard is heuristic** (3-gram Jaccard ≥ 0.75 + identical 5-word opening). It can occasionally
   reject a legitimate line; the pipeline then regenerates, costing a request on rate-limited lanes.
5. **Voice behaviour is device-dependent.** No guarantee of distinct voices; single-voice devices rely on pitch
   separation. Firefox may expose none.
6. **Prompt engineering is tuned per provider** but not versioned or snapshot-tested; drift is only caught by
   manual runs.
7. **No persistence of session history.** Only the top-10 table survives; full sessions are export-only.

## Low
8. Bundle is a single ~480 kB file (≈148 kB gzip) including the WebLLM loader stub.
9. `docs/` has no automated link or freshness checks.
10. No coverage thresholds in CI.
11. `console.warn` is used for diagnostics rather than a structured logger.
12. Game balance (spawn rates, stability regen) is hand-tuned, not data-driven.
