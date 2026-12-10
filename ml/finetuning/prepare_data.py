"""Clean the Kaggle dataset, make stratified train/val/test splits, and write
OpenAI fine-tuning JSONL files (chat format)."""
import argparse, json, os
import pandas as pd
from sklearn.model_selection import train_test_split

SYSTEM = ("You are a text classifier for a depression screening-support tool. "
          "Classify the text as 'Depression' or 'Not Depression'. Reply with the label only.")
LABELS = {0: "Not Depression", 1: "Depression"}

def to_record(text, label):
    return {"messages": [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": text},
        {"role": "assistant", "content": LABELS[int(label)]},
    ]}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--text-col", required=True)
    ap.add_argument("--label-col", required=True)
    ap.add_argument("--out", default="data/processed")
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()

    df = pd.read_csv(a.input)[[a.text_col, a.label_col]].rename(
        columns={a.text_col: "text", a.label_col: "label"})
    df = df.dropna().drop_duplicates(subset="text")
    df["text"] = df["text"].astype(str).str.replace(r"\s+", " ", regex=True).str.strip()
    df = df[df["text"].str.len() > 0]
    df["label"] = df["label"].astype(int)
    print("rows after cleaning:", len(df)); print(df["label"].value_counts())

    train, rest = train_test_split(df, test_size=0.30, stratify=df["label"], random_state=a.seed)
    val, test = train_test_split(rest, test_size=0.50, stratify=rest["label"], random_state=a.seed)

    os.makedirs(a.out, exist_ok=True); os.makedirs("data/splits", exist_ok=True)
    for name, part in [("train", train), ("val", val), ("test", test)]:
        part.to_csv(f"{a.out}/{name}.csv", index=False)
    for name, part in [("train", train), ("val", val)]:
        with open(f"{a.out}/{name}.jsonl", "w", encoding="utf-8") as f:
            for t, l in zip(part["text"], part["label"]):
                f.write(json.dumps(to_record(t, l), ensure_ascii=False) + "\n")
    print("done ->", a.out)

if __name__ == "__main__":
    main()
