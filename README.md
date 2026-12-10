# NABRA (نبرة) — LLM-Based Depression Screening System

> ⚠️ **NABRA is a screening-support tool, not a medical diagnosis.** It does not replace a mental-health professional. If you are in distress or in danger, contact a qualified professional or your local emergency services immediately.

> **Project Status: Work in progress (Graduation Project).** The design and report are complete; the machine-learning scripts are provided but the experiments have not been run yet; the web application (backend/frontend) is not yet implemented in this repository. Sections below describe the **intended design** unless marked otherwise.

**Graduation Project (1)** — Section PC7, College of Computer and Information Sciences (CCIS), Princess Nourah bint Abdulrahman University (PNU), Riyadh, KSA — 1448H
**Supervisor:** Dr. Kashish Ara Shakil

---

## 1. Overview

Many people struggle to recognize early signs of depression, and fixed-response questionnaires limit self-expression. NABRA is designed as an AI-powered web system where users answer guided open-ended questions **in English free text**. The system is designed to:

- classify the responses as **Depression / Not Depression**,
- show an **estimated depression-related score**,
- list **detected indicators** (e.g. sadness, hopelessness, loss of interest, worthlessness, lack of motivation) with levels **Low / Moderate / High**,
- give **explanations** supported by phrases from the user's own text,
- offer **supportive recommendations** and a **Self-Help Resources** page (including professional-help and emergency information),
- let the user **choose** whether to save, review, or delete results.

**Intended users:** adults who can write in English. The training data (public Reddit posts) is general-population text, so NABRA does not claim to be specific to students; students are one possible use case.

## 2. Method

We use a **pre-trained GPT language model** and **fine-tune** it for binary depression-text classification. We do **not** train any model from scratch.

| Approach | Role | Description |
|---|---|---|
| Zero-shot prompting | Baseline | Instruction only, no examples |
| Few-shot prompting | Baseline | Instruction + a few labeled examples |
| Role-based prompting | Baseline | Model assigned a specific role |
| **Fine-tuned GPT** | **Main method** | Pre-trained GPT supervised-fine-tuned on labeled posts |

All approaches are evaluated on the **same held-out test set** using **Accuracy, Precision, Recall, and F1-score**.

### Dataset
**Depression: Reddit Dataset** (Kaggle) — 7,731 English posts: 3,900 *Not Depression* (0) and 3,831 *Depression* (1).
Planned preparation: check missing values, duplicates and labels; normalize whitespace while preserving negations and emotional wording; stratified **70% train / 15% validation / 15% test** split with a fixed seed. See [`data/README.md`](data/README.md). *The raw dataset is not included in this repository.*

### Results
> **Status: Pending.** Experiments have not been run yet. This table will be filled from `results/comparison.csv`.

| Method | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Zero-shot | *Pending* | *Pending* | *Pending* | *Pending* |
| Few-shot | *Pending* | *Pending* | *Pending* | *Pending* |
| Role-based | *Pending* | *Pending* | *Pending* | *Pending* |
| Fine-tuned GPT | *Pending* | *Pending* | *Pending* | *Pending* |

## 3. System architecture (design)

Layered architecture with four layers:

1. **Presentation layer** — web interface: authentication, screening, results, history, self-help, admin dashboard.
2. **Application layer** — authentication, user management, screening management, input validation.
3. **AI processing layer** — text preprocessing, prompt construction, LLM client, classifier, indicator & explanation processor, recommendation generator, output validation.
4. **Data layer** — user data, screening questions, saved screening results.

Database: `Person`, `Screening_Questions`, `Screening_Results` — see [`db/schema.sql`](db/schema.sql).

## 4. Planned features

**User:** sign up / log in / reset password / edit profile / delete account / log out · start a screening · submit English free-text answers · view score, indicators and explanation · receive recommendations · browse self-help & emergency resources · save, view and delete screening history.
**Admin:** log in / log out · view and manage user accounts · view, add, edit and delete screening questions.

Use cases: [`docs/design/use-cases-revised.md`](docs/design/use-cases-revised.md).

## 5. Privacy, security and safety (design commitments)

- Results are saved **only with the user's consent**; users can delete them or their account at any time.
- User answers are **not to be written to application logs**; passwords are **hashed**; connections use **HTTPS**.
- Only the answers (no name/email/phone) are sent to the LLM API.
- **No real user data is used for training** — fine-tuning uses only the public dataset.
- **Hallucination controls (planned):** structured JSON output, schema validation, evidence phrases must appear verbatim in the user's text, handling of low-confidence/invalid input, temperature 0, and a permanent "not a diagnosis" notice.
- Screening questions and recommendations are **to be reviewed by a mental-health specialist** ([`docs/clinical-review.md`](docs/clinical-review.md)) — review is currently pending.

Details: [`docs/privacy-and-safety.md`](docs/privacy-and-safety.md).

## 6. Limitations

- Not 100% accurate; may misclassify because emotional expression in language is complex.
- Depends on the chosen LLM and on the honesty/quality of the user's answers.
- English only.
- Training data comes from Reddit posts, so it may not represent every population or writing style.
- Provides screening and information only — **no diagnosis and no treatment**.

## 7. Repository structure

```
docs/        design, privacy & safety, clinical review, committee feedback log
data/        dataset instructions (raw data not committed)
ml/          baseline_prompting/, finetuning/, evaluation/
backend/     (not yet implemented)
frontend/    (not yet implemented)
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

## 9. Team

- Amani Alzuhayry
- Hanin Alasmari
- Noha Alamawi
- Raneem Alharbi

## 10. License & disclaimer

For academic purposes. Not a medical device. See the `LICENSE` file once added.
