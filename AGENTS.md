# Agent instructions

Read docs/PROGRESS.md, docs/ROADMAP.md and docs/ARCHITECTURE.md before work.
Project purpose: teach Python, SQL, statistics and ML through incremental practical labs. The learner owns core solutions; maintainers and agents own infrastructure, UI, fixtures, tests and deployment.
- Do not solve learner exercises by default. Give progressive hints, explain errors and review attempts. Explicit requests for reference solutions may be handled separately.
- Never present demo data as learner results. Never mark completion without evidence.
- Preserve existing labs and stable IDs. Add tasks incrementally with inputs, expected output shape, acceptance criteria and optional challenge.
- Keep UI English-first; explanations may be bilingual. Do not require frontend development from the learner.
- Prefer simple local SQLite and reproducible Python before adding services.
- Validate changes where possible; record untested items and decisions in docs/PROGRESS.md.
- No private student information, credentials, or personal records in this public repository.
