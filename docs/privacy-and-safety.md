# Privacy, Data Security & Hallucination Handling

> Fill in the final decisions with your supervisor. Items below are the intended design.

## 1. Data privacy
- User answers are processed for analysis; **stored only if the user chooses to save** the result.
- Raw answer text is **not written to server logs**.
- Passwords are hashed (never stored in plain text); HTTPS/TLS everywhere.
- Users can view and delete saved results and their account.
- Secrets live in `.env` (git-ignored).

## 2. Third-party LLM API
- Use the provider's API settings/terms that state API data is not used for model training, and document the retention policy actually in force. (Verify against the provider's current documentation before the defense; do not claim guarantees you have not checked.)
- Send only the minimum needed: the answers, no name, email, or phone.
- No identifiers are attached to API requests.

## 3. Training data
- Fine-tuning uses only the public Kaggle Reddit dataset. **No real NABRA user data is ever used for training.**

## 4. Hallucination & reliability
- Force structured JSON output (label, score, indicators, levels, evidence).
- Validate against a schema; reject/retry malformed output.
- Every evidence phrase must be an exact substring of the user's text, otherwise it is dropped.
- Low-confidence / empty input → neutral message, not a classification.
- Temperature 0 for classification.
- Always show: "This is not a medical diagnosis."
- Report measured error rates (precision/recall) honestly in the evaluation.

## 5. Safety
- Self-Help page includes emergency numbers and professional-help guidance.
- Recommendations are reviewed by a specialist (`clinical-review.md`).
