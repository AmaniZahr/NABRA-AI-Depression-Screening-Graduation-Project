# Revised Use Cases

## Added use cases
| ID | Name | Actor | Summary |
|---|---|---|---|
| UC-17 | Browse Self-Help Resources | User | The user opens the Self-Help Resources page from the dashboard or results page to read self-help material and professional-support information |
| UC-18 | View Emergency Contacts | User | The user views emergency numbers and professional-help options (part of the Self-Help page) |
| (optional) | View About Us / Contact Us | User/Guest | Public informational pages shown in the flowchart |

*Add both to the diagram: User ── Browse Self-Help Resources; Self-Help Resources «include» View Emergency Contacts; Receive Supportive Recommendations «extend» → Browse Self-Help Resources.*

## Corrected order of operations (screening)
Start Screening (UC-7) → Submit Responses (UC-8: validate → analyze) → **Classify** → **Estimated Score (UC-9)** → **Detected Indicators (UC-10)** → **Recommendations (UC-11)** → Save Result? (UC-12) → View History (UC-13) → Delete Results (UC-14).

Fix in UC-8 normal flow:
1. User writes an English free-text answer to each question.
2. User clicks Submit.
3. System checks all questions are answered and input is in English.
4. System sends the answers to the analysis component.
5. System receives the classification, estimated score, indicators with levels, and explanation, and validates them.
6. System generates the supportive recommendations.
7. System displays the result (score, indicators, explanation, recommendations, "not a diagnosis" notice).
8. System offers Save Result (UC-12) and a link to Self-Help Resources (UC-17).

UC-9, UC-10, UC-11 should describe the **display** of values already produced in UC-8 (not recalculation as separate "system calculates" steps).

## Consistency fix (save behavior)
The report currently contradicts itself:
- §4.1.1 (Data Layer) says recommendations are **not stored**,
- UC-12 and Table 30 say recommendations **are stored**.

**Decision (recommended):** stored fields = classification, score, indicators, explanation, recommendations (matches Table 30 and UC-12). Edit §4.1.1 to: *"Screening results, including the recommendations, are stored only when users choose to save them."*
