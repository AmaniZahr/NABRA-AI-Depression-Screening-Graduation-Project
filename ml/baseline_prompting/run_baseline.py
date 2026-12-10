"""Zero-shot / few-shot / role-based prompting baselines on the test split."""
import argparse, os
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

BASE = "Classify the text as 'Depression' or 'Not Depression'. Reply with the label only."
ROLE = ("You are an experienced clinical psychologist assisting a screening-support tool. "
        "This is not a diagnosis. " + BASE)

def build_messages(strategy, text, shots):
    if strategy == "zero_shot":
        return [{"role": "system", "content": BASE}, {"role": "user", "content": text}]
    if strategy == "role_based":
        return [{"role": "system", "content": ROLE}, {"role": "user", "content": text}]
    msgs = [{"role": "system", "content": BASE}]
    for t, l in shots:
        msgs += [{"role": "user", "content": t},
                 {"role": "assistant", "content": "Depression" if l == 1 else "Not Depression"}]
    return msgs + [{"role": "user", "content": text}]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strategy", choices=["zero_shot", "few_shot", "role_based"], required=True)
    ap.add_argument("--model", default=os.getenv("OPENAI_BASE_MODEL", "gpt-4o-mini-2024-07-18"))
    ap.add_argument("--n-shots", type=int, default=4)
    ap.add_argument("--limit", type=int, default=None)
    a = ap.parse_args()

    test = pd.read_csv("data/processed/test.csv")
    if a.limit: test = test.head(a.limit)
    train = pd.read_csv("data/processed/train.csv")
    shots = []
    if a.strategy == "few_shot":
        k = a.n_shots // 2
        s = pd.concat([train[train.label == 1].sample(k, random_state=1),
                       train[train.label == 0].sample(k, random_state=1)])
        shots = list(zip(s.text, s.label))

    preds = []
    for t in test["text"]:
        r = client.chat.completions.create(model=a.model, temperature=0, max_tokens=5,
                                           messages=build_messages(a.strategy, t[:4000], shots))
        out = r.choices[0].message.content.strip().lower()
        preds.append(0 if out.startswith("not") else 1)
    test["pred"] = preds
    os.makedirs("results", exist_ok=True)
    path = f"results/{a.strategy}_{a.model.replace('/', '_')}.csv"
    test.to_csv(path, index=False); print("saved", path)

if __name__ == "__main__":
    main()
