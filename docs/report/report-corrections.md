# Report Corrections — replacement text
> **Status: Internal working document.** Replacement text for the report; to be removed once applied.

Apply these in the Word report. Section numbers refer to the submitted report (PC7 Final Report, 1448H).

## 1. Abstract (paragraph 1 and 2) — remove "students" targeting, state the method
**Replace paragraph 1 with:**
Depression has become a growing mental health concern. Recognizing early signs is not always easy, especially when individuals struggle to understand or express their feelings. Traditional screening methods often rely on fixed-response questionnaires that may not fully reflect personal experiences, while privacy concerns and social stigma can discourage individuals from seeking support.

**Replace paragraph 2 with:**
To address these challenges, this project introduces NABRA, an AI-powered web-based depression screening system designed to support early screening and emotional self-awareness. NABRA fine-tunes a pre-trained Large Language Model (GPT) on a labeled depression dataset and compares it with prompt-engineering baselines (zero-shot, few-shot, and role-based prompting) to analyze users' English free-text responses and identify potential depression-related indicators.

**Last paragraph:** replace "help students better understand their emotions" with "help users better understand their emotions".
**Keywords:** add "Fine-tuning".

## 2. §1.1 Problem Statement — keep the statistics, change the framing
Keep WHO and student-prevalence statistics as *motivation*, but end with:
"Therefore, there is a clear need for a private, accessible, and explainable screening platform that allows people to express their emotions freely and receive early, understandable insights. University students are one group that can benefit from such a platform."

§1.1.2 and the Introduction: replace "among students" → "among users"; "student support" → "user support".

## 3. §1.2 Proposed Solution / Feature Extraction / Model Development / Model Training
**Replace "Model Development" with:**
NABRA uses a pre-trained GPT large language model that is fine-tuned for binary classification of text as Depression or Not Depression. Fine-tuning is compared against three prompt-engineering baselines: (1) zero-shot prompting, (2) few-shot prompting, and (3) role-based prompting. No model is trained from scratch.

**Replace "Model Training" with:**
The dataset is split (stratified, fixed random seed) into 70% training, 15% validation, and 15% test sets. The training and validation sets are used to fine-tune the pre-trained GPT model through supervised fine-tuning, in which each example consists of an instruction, the post text, and the correct label. The test set is never used during fine-tuning or prompt design, and is used only for final evaluation. The prompt-engineering baselines are developed using only the training set.

**Replace "Feature Extraction" first sentence** "The system will use a pre-trained LLM with prompt engineering…" with: "The system uses the fine-tuned LLM together with a structured prompt to analyze the submitted text."

**Add to Model Evaluation:** "All approaches (zero-shot, few-shot, role-based, and fine-tuned) are evaluated on the same test set, and the results are compared using Accuracy, Precision, Recall, and F1-score."

## 4. Consistency edits (search the whole report)
| Find | Replace with |
|---|---|
| "pre-trained LLM with prompt engineering" (as the only method) | "fine-tuned pre-trained LLM, with prompt engineering as a baseline" |
| "without modifying its underlying parameters" | delete |
| "analyzes students English free-text responses" | "analyzes users' English free-text responses" |
| "for university students across different age groups" (Table 1, Domain & Users) | "for adult users who can write in English" |
| Table 1 Design Method: "analyzed by an LLM using prompt engineering" | "analyzed by a fine-tuned LLM (compared with prompt-engineering baselines)" |
| Table 1 Software: "such as GPT, Gemini, or Llama" | "OpenAI GPT" (be specific; same as §3.1.2) |
| §1.3.1 "initial release targets educational institutions" | "initial release targets general adult users" |
| "PROMPT-BASED DEPRESSION DETECTION SYSTEM" (title) | Optional: "LLM-BASED DEPRESSION DETECTION SYSTEM" |
| §3.1.2 item 4 "Prompt Engineering Framework: LangChain" | "Prompt Engineering & Fine-tuning: OpenAI API (LangChain optional)" |
| §3.1.2 item 3 "GPT-4o or equivalent" | Name the exact fine-tunable model you actually use |

Also fix the numbering typo in §1.3.2 (two items numbered "2") and the "Q-numbers" if any.

## 5. §1.3.2 Limitations — replace with
1. The system is not 100% accurate and may misclassify text because emotional expression in language is complex.
2. It relies on the selected language model and on the quality and honesty of user responses.
3. It supports English only.
4. The training data comes from Reddit posts and may not represent all populations or writing styles.
5. The system does not provide diagnosis or treatment; it is for screening and informational purposes only.

## 6. §2.3 Comparison tables — study names instead of numbers (Commitee's comment)
In **Table 11**, replace the first column labels:
| Old | New |
|---|---|
| Study 1 [18] | Chain-of-Thought Prompting (2025) [18] |
| Study 2 [19] | Sentence Completion Test (2025) [19] |
| Study 3 [14] | Diary Text Screening (2024) [14] |
| Study 4 [15] | Explainable Detection on Social Media (2024) [15] |
| Study 5 [20] | Multi-Modal Audio-Visual LLM [20] |
| Study 6 [21] | Depression & Suicide in Patient Narratives [21] |
| Study 7 [22] | DORIS (2025) [22] |
| Study 8 [23] | LLMs in Mental Health Applications (2024) [23] |

Add a column **"Fine-tuning evaluated"** next to "Multiple Prompting strategies evaluated", and tick it for NABRA and for the studies that used fine-tuning/PEFT (e.g. the diary-text study fine-tuned GPT-3.5; check the others in your own tables before ticking). Do the same in the §2.2 headings and in the presentation slides.

## 7. §3.2.2 Use cases — see `docs/design/use-cases-revised.md`

## 8. §4.1.1 Data Layer
Replace "while personalized recommendations are not stored in the database" with "and are stored together with the recommendations only when users choose to save them".
In the **AI Processing Layer** paragraph add: "an Output Validator that checks the structure of the model's output and verifies that evidence phrases appear in the user's text".

## 9. New short sections to add
**§1.3.3 Ethical, Privacy and Safety Considerations:** summarize `docs/privacy-and-safety.md` (consent-based saving, minimum data to the API, no real user data in training, hallucination controls, specialist review, not-a-diagnosis notice).
**Appendix B:** add the specialist's review record.
