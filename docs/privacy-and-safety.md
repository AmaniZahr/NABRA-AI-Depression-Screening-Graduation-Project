# Privacy, Data Security & Hallucination Handling

## 1. What data exists
| Data | Stored? | Notes |
|---|---|---|
| Account (name, email, phone, password) | Yes | Password stored only as a hash |
| Answers typed during screening | **No**, unless the user saves the result | Not written to logs |
| Saved results (classification, score, indicators, explanation, recommendations, date) | Only if the user presses Save | User can delete any time; deleting the account deletes its results |

## 2. Protecting user text when using an LLM API
1. Send **only the answers** — never name, email, phone or user ID.
2. Use the provider's **API** (not a consumer chat app) and its settings/terms about data usage and retention; **we document the terms that apply to our account** and cite them in the report. *(Check the provider's current policy before the defense and state only what it actually guarantees.)*
3. No logging/monitoring tool captures request or response bodies.
4. API keys live in environment variables (`.env`, git-ignored), never in code.
5. All traffic uses HTTPS; database access restricted to the backend.
6. Residual risk is acknowledged honestly in the limitations: text must leave our server to reach the provider; for a production deployment a self-hosted open model would remove this dependency.

## 3. Training data
Fine-tuning uses only the public Kaggle Reddit dataset. **No NABRA user data is ever used for training or evaluation.**

## 4. Hallucination & reliability controls
1. Model must return **JSON** in a fixed schema (label, score, indicators, levels, evidence, explanation).
2. Output is **validated**; malformed output is retried once, then an error is shown.
3. Every **evidence phrase must appear verbatim** in the user's text; otherwise it is dropped.
4. Indicators come from a **closed list**; anything else is discarded.
5. **Temperature = 0** for classification.
6. Very short, empty, non-English or off-topic input → ask the user to rewrite, no classification.
7. Both the screening questions and recommendation templates are specialist-reviewed, ensuring no free-form medical advice is generated.
8. A permanent notice: *"This is a screening aid, not a diagnosis"*.
9. Measured errors (precision/recall, false negatives) are reported openly.

## 5. Safety
- Self-Help Resources page shows professional-support and emergency information.
- The estimated score method is validated and described as "estimated", not clinical.
- After the specialist reviews the screening questionnaire and recommendation templates, the review record will be saved in: `clinical-review.md`.
