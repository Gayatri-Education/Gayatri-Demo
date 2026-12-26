## Linked Issue
Refs #<issue_number> (or `Closes #<issue_number>`)

## Problem
Describe the concrete bug, security gap, performance issue, or feature need in 2–4 sentences.

## Architecture & Files Changed
List the exact modules/files modified and why this design is minimal and maintainable.

## Test Evidence
Paste the exact command(s) run (e.g. `pytest`, `npx tsc --noEmit`, `npm run lint`) and output summary proving your change works.

## Live Platform Context
Reference the relevant DBERT live surface or documentation:
- Sovereign Website: https://dbert.in
- LMS Portal: https://lms.dbert.in
- Verified Outcomes Feed: https://dbert.in/outcomes

## Pre-Merge Checklist
- [ ] Linked to an official GitHub Issue (`Refs #N` / `Closes #N`)
- [ ] Scoped diff (no unrelated refactors, `node_modules/`, `.venv/`, or large raw CSV/PDF files)
- [ ] Zero secrets, API keys, `.env` values, or unmasked PII
- [ ] Tests/checks pass locally
