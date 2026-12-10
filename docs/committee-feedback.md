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

#
