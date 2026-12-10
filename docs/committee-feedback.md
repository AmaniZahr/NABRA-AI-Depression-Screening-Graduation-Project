# Committee Feedback & How We Addressed It

| # | Committee comment | What we changed | Where | Status |
|---|---|---|---|---|
| 1 | Recommendations and screening questions need a specialist | Questions, recommendations and self-help/emergency text are reviewed and signed off by a licensed mental-health specialist; reviewer, date and changes are recorded | `docs/clinical-review.md`, `db/seed_questions.sql` | ⏳ Need specialist review |
| 2 | Unclear what the model is: trained from scratch, fine-tuned, or prompt engineering? | One clear method: fine-tune a pre-trained GPT; prompt engineering (zero-/few-shot, role-based) is the baseline; nothing trained from scratch. Report wording unified everywhere (see `report-corrections.md` §1–4) | `README.md`, `docs/report/report-corrections.md`, `ml/` | ✅ Text ready, apply to report |
| 3 | Missing use cases (e.g. Self-Help page) and wrong order of operations | Added UC "Browse Self-Help Resources" and "View Emergency Contacts"; reordered Submit→Analyze→Score→Indicators→Recommendations→Save; fixed save inconsistency | `docs/design/use-cases-revised.md` | ✅ Text ready, redraw diagram |
| 4 | How do we handle hallucination? | Structured JSON, schema validation, verbatim-evidence check, low-confidence handling, temperature 0, specialist-reviewed recommendations, honest error reporting | `docs/privacy-and-safety.md` §4 | ✅ |
| 5 | How is user data kept private? How do we ensure the API does not leak user text? | Minimum data sent, no identifiers, no logging of text, TLS, hashed passwords, consent-based saving; provider's API data-usage/retention terms documented; no real user data in training | `docs/privacy-and-safety.md` §1–3 | ⏳ Verify provider terms before the defense |
| 6 | Targeting students is wrong because the training data is general | Target changed to general adult English-writing users; students only as an example use case | `README.md`, `report-corrections.md` §1–3 | ✅ Text ready |
| 7 | GP2 presentation: English, respect time, write study names not numbers | Slides in English, timed rehearsals, comparison table uses study names | `docs/presentation/checklist.md`, `report-corrections.md` §6 | ⏳ Slides |

# Committee Feedback & How We Addressed It

> **Status: Work in progress.** This log tracks the points raised during the Graduation Project (1) defense and the corrections the team is applying. Items marked *Pending* are not finished yet.

| # | Committee comment | Planned / applied change | Where | Status |
|---|---|---|---|---|
| 1 | Recommendations and screening questions need a specialist | Review of questions, recommendations and self-help/emergency text by a mental-health specialist | `docs/clinical-review.md` | *Pending* |
| 2 | Unclear what the model is: from scratch, fine-tuned, or prompt engineering? | One method: fine-tune a pre-trained GPT; prompt engineering is the baseline; nothing trained from scratch | `README.md`, report | *In progress* (report text being updated) |
| 3 | Missing use cases (e.g. Self-Help page) and wrong order of operations | Add Self-Help and Emergency Contacts use cases; reorder screening flow; fix save inconsistency | `docs/design/use-cases-revised.md` | *In progress* (diagram to be redrawn) |
| 4 | How do we handle hallucination? | Structured output, validation, verbatim-evidence check, input checks, reviewed recommendations | `docs/privacy-and-safety.md` §4 | *Designed*, not yet implemented |
| 5 | How is user data kept private / does the API leak text? | Minimum data sent, no text logging, consent-based saving, no real user data in training; provider terms to be verified | `docs/privacy-and-safety.md` §1–3 | *Pending* (provider terms) |
| 6 | Targeting students is wrong: training data is general | Target changed to general adult English-writing users | `README.md`, report | *In progress* (report text being updated) |
| 7 | Presentation in English, respect time limit, study names instead of numbers | Slides in English, timed rehearsal, names in comparison table | `docs/presentation/checklist.md`, report | *Pending* |
