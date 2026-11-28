"""
run_confusion_matrix.py
Prints full sklearn confusion matrix, TP / FP / FN / TN per class,
and classification report for the Logistic Regression category classifier.
Run from backend/: python run_confusion_matrix.py
"""
import sys, os, warnings
warnings.filterwarnings("ignore")
os.environ["PYTHONWARNINGS"] = "ignore"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import joblib
import numpy as np
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    accuracy_score,
)

SEP  = "=" * 68
SEP2 = "-" * 68

# ── 1. Load test data ────────────────────────────────────────────────
print(SEP)
print("  ConfiTicketAI — Logistic Regression — Confusion Matrix")
print(SEP)

print("\n[1/4] Loading test data...")
from ml.data_loader import load_training_data, train_val_test_split
df = load_training_data()
_, _, test_df = train_val_test_split(df)

text_col  = "text"
label_col = "category"
y_test    = test_df[label_col].tolist()
print(f"      Test rows : {len(test_df)}")

# ── 2. Transform with SAVED FeatureEngineer ──────────────────────────
print("[2/4] Loading saved FeatureEngineer...")
fe     = joblib.load(os.path.join("ml", "artifacts", "tfidf_vectorizer.pkl"))
X_test = fe.transform(test_df[text_col].tolist(), test_df)
print(f"      Feature dimensions : {X_test.shape[1]}")

# ── 3. Load saved CategoryClassifier and predict BATCH ───────────────
print("[3/4] Loading model — predicting all 1,501 samples at once...")
from ml.models.category_classifier import CategoryClassifier
clf     = CategoryClassifier.load()
# clf.predict() is single-sample; use the underlying sklearn estimator directly
y_pred  = clf.classifier.predict(X_test)   # <-- batch predict
classes = list(clf.classes_)
print(f"      Classes ({len(classes)}): {classes}")
print(f"      Predictions shape  : {len(y_pred)}")

# ── 4. All metrics ───────────────────────────────────────────────────
print("\n[4/4] Computing all metrics...\n")

n         = len(y_test)
correct   = int(np.sum(np.array(y_test) == np.array(y_pred)))
incorrect = n - correct
acc       = correct / n

print(SEP)
print("  OVERALL SUMMARY")
print(SEP)
print(f"  Test Samples : {n}")
print(f"  Correct      : {correct}")
print(f"  Incorrect    : {incorrect}")
print(f"  Accuracy     : {acc * 100:.4f}%")

# ── Raw confusion matrix ─────────────────────────────────────────────
cm = confusion_matrix(y_test, y_pred, labels=classes)

print("\n" + SEP)
print("  CONFUSION MATRIX")
print("  Rows = Actual class   |   Columns = Predicted class")
print(SEP)

col_w   = 7
row_lbl = 15
header  = " " * (row_lbl + 2) + "".join(f"{c[:6]:>{col_w}}" for c in classes)
print(header)
print(SEP2)
for i, actual in enumerate(classes):
    row = "".join(f"{cm[i, j]:>{col_w}d}" for j in range(len(classes)))
    print(f"{actual:>{row_lbl}}  {row}")
print(SEP2)
col_tots = "".join(f"{int(cm[:, j].sum()):>{col_w}d}" for j in range(len(classes)))
print(f"{'(Col Totals)':>{row_lbl}}  {col_tots}")

# ── Per-class TP / FP / FN / TN ─────────────────────────────────────
print("\n" + SEP)
print("  PER-CLASS TP / FP / FN / TN  (One-vs-Rest)")
print(SEP)
hdr = (f"{'Class':>15}  {'TP':>5}  {'FP':>5}  {'FN':>5}  {'TN':>6}  "
       f"{'Precision':>9}  {'Recall':>7}  {'F1-Score':>8}  {'Support':>7}")
print(hdr)
print(SEP2)

sum_tp = sum_fp = sum_fn = sum_tn = 0
rows_data = []

for i, cls in enumerate(classes):
    tp  = int(cm[i, i])
    fp  = int(cm[:, i].sum() - tp)   # other classes → predicted as cls
    fn  = int(cm[i, :].sum() - tp)   # cls → predicted as other
    tn  = int(cm.sum() - tp - fp - fn)

    support   = int(cm[i, :].sum())
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall    = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1        = (2 * precision * recall / (precision + recall)
                 if (precision + recall) > 0 else 0.0)

    sum_tp += tp; sum_fp += fp; sum_fn += fn; sum_tn += tn
    rows_data.append((cls, tp, fp, fn, tn, precision, recall, f1, support))

    print(f"{cls:>15}  {tp:>5d}  {fp:>5d}  {fn:>5d}  {tn:>6d}  "
          f"{precision:>9.4f}  {recall:>7.4f}  {f1:>8.4f}  {support:>7d}")

print(SEP2)
print(f"{'TOTAL':>15}  {sum_tp:>5d}  {sum_fp:>5d}  {sum_fn:>5d}  {sum_tn:>6d}")

n_cls    = len(classes)
mac_prec = sum(r[5] for r in rows_data) / n_cls
mac_rec  = sum(r[6] for r in rows_data) / n_cls
mac_f1   = sum(r[7] for r in rows_data) / n_cls
print(f"\n  Macro Avg Precision : {mac_prec:.4f}")
print(f"  Macro Avg Recall    : {mac_rec:.4f}")
print(f"  Macro Avg F1-Score  : {mac_f1:.4f}")

# ── Full sklearn classification report ──────────────────────────────
print("\n" + SEP)
print("  SKLEARN CLASSIFICATION REPORT")
print(SEP)
print(classification_report(y_test, y_pred, labels=classes, digits=4))

# ── Misclassification detail ─────────────────────────────────────────
errors = [(a, p) for a, p in zip(y_test, y_pred) if a != p]
print(SEP)
print(f"  MISCLASSIFICATIONS  (total: {len(errors)})")
print(SEP)
if len(errors) == 0:
    print("  None — perfect classification on this test set.")
else:
    from collections import Counter
    for (actual, predicted), count in Counter(errors).most_common():
        print(f"  Actual: {actual:<15}  →  Predicted: {predicted:<15}  Count: {count}")

print("\n" + SEP)
print("  Done.")
print(SEP)
