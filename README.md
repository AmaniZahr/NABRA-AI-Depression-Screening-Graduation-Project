# NABRA (نبرة) — LLM-Based Depression Screening System

> ⚠️ **NABRA is a screening-support tool, not a medical diagnosis.** It does not replace a mental-health professional. If you are in distress or in danger, contact a qualified professional or your local emergency services immediately.

**Graduation Project (1)** — Section PC7, College of Computer and Information Sciences (CCIS), Princess Nourah bint Abdulrahman University (PNU), Riyadh, KSA — 1448H
**Supervisor:** Dr. Kashish Ara Shakil

---

## 1. Overview

Many people struggle to recognize early signs of depression, and fixed-response questionnaires limit self-expression. NABRA is an AI-powered web system where users answer guided open-ended questions **in English free text**. The system then:

- classifies the responses as **Depression / Not Depression**,
- shows an **estimated depression-related score**,
- lists **detected indicators** (e.g. sadness, hopelessness, loss of interest, worthlessness, lack of motivation) with levels **Low / Moderate / High**,
- gives **explanations** supported by phrases from the user's own text,
- offers **supportive recommendations** and a **Self-Help Resources** page (including professional-help and emergency information),
- lets the user **choose** whether to save, review, or delete results.

**Intended users:** adults who can write in English. The training data (public Reddit posts) is general-population text, so NABRA does not claim to be specific to students; students are one possible use case.

## 2. Method (what exactly we do)

We use a **pre-trained GPT language model** and **fine-tune** it for binary depression-text classification. We do **not** train any model from scratch.

| Approach | Role | Description |
|---|---|---|
| Zero-shot prompting | Baseline | Instruction only, no examples |
| Few-shot prompting | Baseline | Instruction + a few labeled examples |
| Role-based prompting | Baseline | Model assigned a specific role |
| **Fine-tuned GPT** | **Main method** | Pre-trained GPT supervised-fine-tuned on labeled posts |

All approaches are evaluated on the **same held-out test set** using **Accuracy, Precision, Recall, and F1-score**. Prompt engineering is also used inside the application to produce a structured output (indicators, levels, explanation).

### Dataset
**Depression: Reddit Dataset** (Kaggle) — 7,731 English posts: 3,900 *Not Depression* (0) and 3,831 *Depression* (1).
Cleaning: missing values, duplicates, label checks, whitespace normalization (negations and emotional wording are preserved). Stratified split **70% train / 15% validation / 15% test** with a fixed seed. See [`data/README.md`](data/README.md). *The raw dataset is not included in this repository.*

### Results
| Method | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Zero-shot | TBD | TBD | TBD | TBD |
| Few-shot | TBD | TBD | TBD | TBD |
| Role-based | TBD | TBD | TBD | TBD |
| Fine-tuned GPT | TBD | TBD | TBD | TBD |

*(Filled in from `results/comparison.csv` after the experiments are run.)*

## 3. System architecture

Layered architecture with four layers:

1. **Presentation layer** — web interface: authentication, screening, results, history, self-help, admin dashboard.
2. **Application layer** — authentication, user management, screening management, input validation.
3. **AI processing layer** — text preprocessing, prompt construction, LLM client, classifier, indicator & explanation processor, recommendation generator, output validation.
4. **Data layer** — user data, screening questions, saved screening results.

Database: `Person`, `Screening_Questions`, `Screening_Results` — see [`db/schema.sql`](db/schema.sql).

## 4. Main features

**User:** sign up / log in / reset password / edit profile / delete account / log out · start a screening · submit English free-text answers · view score, indicators and explanation · receive recommendations · browse self-help & emergency resources · save, view and delete screening history.
**Admin:** log in / log out · view and manage user accounts · view, add, edit and delete screening questions.

Updated use cases: [`docs/design/use-cases-revised.md`](docs/design/use-cases-revised.md).

## 5. Privacy, security and safety

- Results are saved **only with the user's consent**; users can delete them or their account at any time.
- User answers are **not written to application logs**; passwords are **hashed**; connections use **HTTPS**.
- Only the answers (no name/email/phone) are sent to the LLM API.
- **No real user data is ever used for training** — fine-tuning uses only the public dataset.
- **Hallucination controls:** structured JSON output, schema validation, evidence phrases must appear verbatim in the user's text, low-confidence/invalid input handling, temperature 0, and a permanent "not a diagnosis" notice.
- Screening questions and recommendations are reviewed by a mental-health specialist ([`docs/clinical-review.md`](docs/clinical-review.md)).

Details: [`docs/privacy-and-safety.md`](docs/privacy-and-safety.md).

## 6. Limitations

- Not 100% accurate; may misclassify because emotional expression in language is complex.
- Depends on the chosen LLM and on the honesty/quality of the user's answers.
- English only.
- Training data comes from Reddit posts, so it may not represent every population or writing style.
- Provides screening and information only — **no diagnosis and no treatment**.

## 7. Repository structure

```
docs/        report corrections, revised design, committee feedback log, privacy & safety, clinical review
data/        dataset instructions and splits (raw data not committed)
ml/          baseline_prompting/, finetuning/, evaluation/
backend/     authentication, screening, LLM client, input validation
frontend/    web pages (including Self-Help Resources)
db/          schema.sql
```

## 8. Getting started (ML part)

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env     # add your own API key; never commit it

python ml/finetuning/prepare_data.py --input data/raw/<file>.csv --text-col <text_column> --label-col <label_column>
python ml/baseline_prompting/run_baseline.py --strategy zero_shot      # also few_shot, role_based
python ml/finetuning/run_finetune.py
python ml/evaluation/evaluate.py --predictions results/*.csv
```

## 9. Committee feedback

How each point from the defense was addressed: [`docs/committee-feedback.md`](docs/committee-feedback.md).

## 10. Team

| Name | Student ID |
|---|---|
| Hanin Alasmari | 445008729 |
| Amani Alshahrany | 444009263 |
| Noha Alamawi | 444008833 |
| Raneem Alharbi | 442001788 |

*(If the repository is public, consider removing student IDs.)*

## 11. License & disclaimer

For academic purposes. Not a medical device. Choose a license before making the repository public.
