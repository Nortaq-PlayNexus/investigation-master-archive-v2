# Developer Guide

## Layout
See `ARCHITECTURE.md`. Game logic lives in `src/game/*` and is framework-free except where noted in
`export.ts` (DOM download) and `speech.ts` (Web Speech). UI lives in `src/components/*`.

## Commands
```bash
npm run dev          # dev server
npm run build        # single-file production build
npx tsc --noEmit     # type-check
npx vitest run       # unit tests
```

## Conventions
- Persisted data goes through `validate.ts`; never trust localStorage.
- All session figures shown to users must come from `computeSessionStats` (or equally derived data).
- New engines implement the `Provider` interface in `brain.ts`; add pacing (`interval`, `cooldown`) and mark keyless
  lanes so the global gate applies.
- New sparks go in `subjects.ts`; include mode, concepts, questions and images.
- New cast members go in `models.ts`; keep names fictional.

## Testing notes
Vitest runs in Node. Canvas, Web Speech and React are not available there; tests target pure modules. When changing
conversation scheduling, re-run the headless harness pattern (stub `window`/`document`/`requestAnimationFrame`) used
during the audit and described in `TEST_REPORT.md`.
