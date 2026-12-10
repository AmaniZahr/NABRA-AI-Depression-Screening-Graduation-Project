# Privacy, Data Security & Hallucination Handling

> **Status: Design document — partly pending.**
> The measures below describe the intended design of NABRA and have not been implemented or tested yet. The LLM provider's API data-usage and retention terms are still being verified; section 2 will state the confirmed terms once the team completes that check.

## 1. What data exists
| Data | Stored? | Notes |
|---|---|---|
| Account (name, email, phone, password) | Yes | Password stored only as a hash |
| Answers typed during screening | **No**, unless the user saves the result | Not to be written to logs |
| Saved results (classification, score, indicators, explanation, recommendations, date) | Only if the user presses Save | User can delete any time; deleting the account deletes its results |

## 2. Protecting user text when using an LLM API
1. Send **only the answers** — never name, email, phone or user ID.
2. Use the provider's **API** (not a consumer chat app) and its settings/terms about data usage and retention. *Provider terms: Pending verification.*
3. No logging/monitoring tool captures request or response bodies.
4. API keys live in environment variables (`.env`, git-ignored), never in code.
5. All traffic uses HTTPS; database access restricted to the backend.
6. Residual risk: text must leave our server to reach the provider. For a production deployment, a self-hosted model could remove this dependency.

## 3. Training data
Fine-tuning uses only the public Kaggle Reddit dataset. **No NABRA user data is used for training or evaluation.**

## 4. Hallucination & reliability controls (planned)
1. Model must return **JSON** in a fixed schema (label, score, indicators, levels, evidence, explanation).
2. Output is **validated**; malformed output is retried once, then an error is shown.
3. Every **evidence phrase must appear verbatim** in the user's text; otherwise it is dropped.
4. Indicators come from a **closed list**; anything else is discarded.
5. **Temperature = 0** for classification.
6. Very short, empty, non-English or off-topic input → ask the user to rewrite, no classification.
7. Recommendations come from **templates to be reviewed by a specialist** and selected by result/indicators, not free-form medical advice.
8. A permanent notice: *"This is a screening aid, not a diagnosis"*.
9. Measured errors (precision/recall, false negatives) will be reported openly.

## 5. Safety
- The Self-Help Resources page shows professional-support and emergency information.
- The estimated score method is described as "estimated", not clinical.
- Specialist review: **Pending** — see `clinical-review.md`.
