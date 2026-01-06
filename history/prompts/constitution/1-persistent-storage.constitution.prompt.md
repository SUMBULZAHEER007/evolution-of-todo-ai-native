---
id: 1
title: Persistent Storage Constitution
stage: constitution
date: 2026-01-06
surface: agent
model: gpt-4
feature: none
branch: main
user: sumbul
command: /sp.constitution Phase 2 – Persistent Todo Storage
labels: [constitution, persistence, storage, phase2]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution 
Phase: Phase 2 – Persistent Todo Storage

STRICT:
- Explain WHY persistence is introduced
- Define principles and constraints
- Explicitly list non-goals
- Do NOT include specification, plan, or tasks

## Response snapshot

I'll now create the constitution for Phase 2 - Persistent Todo Storage, following the template structure and incorporating the specific requirements for this phase.

## Outcome

- ✅ Impact: Updated constitution to Phase 2 with persistence focus
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md updated
- 🔁 Next prompts: /sp.spec
- 🧠 Reflection: Successfully created Phase 2 constitution with persistence requirements while maintaining Phase 1 functionality

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A