# Committee Feedback & How We Addressed It

Status values: TODO / IN PROGRESS / DONE

| # | Committee comment | Our response | Where in repo | Status |
|---|---|---|---|---|
| 1 | Recommendations and screening questions need a specialist | Questions and recommendations reviewed by a licensed mental-health specialist; reviewer/date recorded | `docs/clinical-review.md`, `db/seed_questions.sql` | TODO |
| 2 | Unclear model type: trained from scratch, fine-tuned, or prompt engineering? | Single clear method: fine-tune a pre-trained GPT; prompt engineering is the baseline. Nothing trained from scratch. Report wording unified | `README.md`, `ml/` | TODO (update report text) |
| 3 | Missing use cases (e.g. Self-Help page) and wrong order of operations | Use cases revised and re-ordered | `docs/design/` | TODO |
| 4 | How do we handle model hallucination? | Structured JSON output, schema validation, evidence phrases must come from user text, low-confidence handling, disclaimer | `docs/privacy-and-safety.md` | TODO |
| 5 | How is user data kept private? How do we ensure the API does not leak answers? | Provider no-training / data-retention settings, no logging of text, TLS, save-only-with-consent, no real user data in training | `docs/privacy-and-safety.md` | TODO |
| 6 | Targeting students is wrong: training data is general | Target changed to general adult users | `README.md`, report | TODO |
| 7 | GP2 presentation: English, respect time limit, write study names (not numbers) in comparison table | Slides in English, timed rehearsal, table uses study names | `docs/presentation/` | TODO |
