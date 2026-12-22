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
| 8 | Spelling typos in the Application Architecture diagram ("Presenataion", "Processeor") | Fix typos to "Presentation Layer" and "Indicator & Explanation Processor" | Application Architecture diagram, report | *Pending* (diagram to be updated) |
