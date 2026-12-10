"""Compute Accuracy / Precision / Recall / F1 for one or more prediction files
(CSV with columns: label, pred)."""
import argparse, os
import pandas as pd
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, confusion_matrix

ap = argparse.ArgumentParser()
ap.add_argument("--predictions", nargs="+", required=True)
a = ap.parse_args()

rows = []
for p in a.predictions:
    d = pd.read_csv(p)
    pr, rc, f1, _ = precision_recall_fscore_support(d.label, d.pred, average="binary", pos_label=1)
    rows.append({"run": os.path.basename(p), "accuracy": accuracy_score(d.label, d.pred),
                 "precision": pr, "recall": rc, "f1": f1})
    print(os.path.basename(p), "\n", confusion_matrix(d.label, d.pred))
res = pd.DataFrame(rows).round(4)
print(res.to_string(index=False))
os.makedirs("results", exist_ok=True)
res.to_csv("results/comparison.csv", index=False)
