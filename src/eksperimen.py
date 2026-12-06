"""SPRINT 1 (L4): baseline + 3 model, 5-fold stratified CV pada DATA LATIH, confusion matrix 3x3 (out-of-fold).
Data uji TIDAK disentuh di sini (dipakai satu kali di src/evaluasi_akhir.py)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay, f1_score, make_scorer, recall_score, precision_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict, cross_validate
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from umum import KELAS, ROOT, SEED, bagi

recall_tinggi = make_scorer(recall_score, labels=["tinggi"], average="macro")
prec_tinggi = make_scorer(precision_score, labels=["tinggi"], average="macro", zero_division=0)


def model_awal():
    return {
        "Baseline": DummyClassifier(strategy="most_frequent"),
        "LogReg": make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", max_iter=1000)),
        "RandomForest": RandomForestClassifier(n_estimators=200, min_samples_leaf=3, class_weight="balanced", random_state=SEED),
        "MLP": make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=(16,), max_iter=2000, random_state=SEED)),
    }


if __name__ == "__main__":
    X_train, X_test, y_train, y_test = bagi()
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    baris = []
    for nama, m in model_awal().items():
        h = cross_validate(m, X_train, y_train, cv=cv, return_train_score=True,
                           scoring={"macro_f1": "f1_macro", "recall_tinggi": recall_tinggi, "precision_tinggi": prec_tinggi})
        baris.append({"model": nama,
                      "macro_f1": h["test_macro_f1"].mean(), "macro_f1_std": h["test_macro_f1"].std(),
                      "recall_tinggi": h["test_recall_tinggi"].mean(), "precision_tinggi": h["test_precision_tinggi"].mean(),
                      "macro_f1_latih": h["train_macro_f1"].mean()})
    tabel = pd.DataFrame(baris).round(3)
    tabel.to_csv(ROOT / "reports" / "hasil_cv.csv", index=False)
    print(tabel.to_string(index=False))

    # confusion matrix 3x3 out-of-fold untuk model terbaik (macro F1 CV), tanpa menyentuh data uji
    terbaik = tabel.sort_values("macro_f1", ascending=False).iloc[0]["model"]
    pred = cross_val_predict(model_awal()[terbaik], X_train, y_train, cv=cv)
    fig, ax = plt.subplots(figsize=(5, 4.2))
    ConfusionMatrixDisplay.from_predictions(y_train, pred, labels=KELAS, ax=ax, cmap="Blues", colorbar=False)
    ax.set_title(f"Confusion matrix 3×3 ({terbaik}, out-of-fold CV)")
    fig.tight_layout(); fig.savefig(ROOT / "reports" / "figures" / "cm_cv.png", dpi=300)
    ct = pd.crosstab(pd.Series(y_train.values, name="aktual"), pd.Series(pred, name="prediksi")).reindex(index=KELAS, columns=KELAS, fill_value=0)
    ct.to_csv(ROOT / "reports" / "cm_cv.csv")
    print("\nModel terbaik (macro F1 CV):", terbaik); print(ct)
