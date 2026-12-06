"""SPRINT 2 (L5): diagnosis, minimal dua strategi perbaikan, tabel sebelum-sesudah, ambang prioritas dari CV.
Semua pemilihan memakai CV pada DATA LATIH. Menyimpan model final ke models/model_stres.joblib dan ambang ke models/config.json."""
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, f1_score, recall_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from umum import FITUR, KELAS, ROOT, SEED, bagi

X_train, X_test, y_train, y_test = bagi()
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)


def lr(**kw):
    return make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, **kw))


def ukur(proba, kelas, ambang=None):
    """Prediksi dari probabilitas OOF; bila ambang diberikan, P(tinggi) >= ambang -> 'tinggi'."""
    idx = np.argmax(proba, axis=1); pred = np.array(kelas)[idx]
    if ambang is not None:
        pred = np.where(proba[:, list(kelas).index("tinggi")] >= ambang, "tinggi", pred)
    return pred


def ringkas(nama, pred):
    cm = confusion_matrix(y_train, pred, labels=KELAS)
    return {"tahap": nama, "macro_f1": f1_score(y_train, pred, average="macro"),
            "recall_tinggi": recall_score(y_train, pred, labels=["tinggi"], average="macro"),
            "tinggi_ke_rendah": int(cm[2, 0]), "tinggi_ke_sedang": int(cm[2, 1])}


baris = []
# Strategi 0 (sebelum): Logistic Regression tanpa class weight
p0 = cross_val_predict(lr(), X_train, y_train, cv=cv, method="predict_proba")
baris.append(ringkas("0. LogReg tanpa class weight", ukur(p0, ["rendah", "sedang", "tinggi"])))

# Strategi 1: class weight balanced
p1 = cross_val_predict(lr(class_weight="balanced"), X_train, y_train, cv=cv, method="predict_proba")
baris.append(ringkas("1. + class weight balanced", ukur(p1, ["rendah", "sedang", "tinggi"])))

# Strategi 2: GridSearchCV (scoring macro F1) atas C
gs = GridSearchCV(lr(class_weight="balanced"), {"logisticregression__C": [0.01, 0.1, 0.3, 1, 3, 10, 100]},
                  scoring="f1_macro", cv=cv).fit(X_train, y_train)
C_terbaik = gs.best_params_["logisticregression__C"]
final = lr(class_weight="balanced", C=C_terbaik)
p2 = cross_val_predict(final, X_train, y_train, cv=cv, method="predict_proba")
kelas = sorted(KELAS)                                  # urutan classes_ sklearn (alfabet)
baris.append(ringkas(f"2. + GridSearchCV (C={C_terbaik})", ukur(p2, kelas)))

# Strategi 3: aturan prioritas -- ambang P(tinggi) dari CV (bukan dari data uji)
grid = np.round(np.arange(0.10, 0.81, 0.05), 2)
kand = []
for t in grid:
    r = ringkas("", ukur(p2, kelas, t)); r["ambang"] = float(t); kand.append(r)
kand = pd.DataFrame(kand)
kand.drop(columns="tahap").round(3).to_csv(ROOT / "reports" / "kandidat_ambang.csv", index=False)
memenuhi = kand[kand.recall_tinggi >= 0.85]            # target "sangat baik" panduan; fallback ke >= 0.80
if memenuhi.empty:
    memenuhi = kand[kand.recall_tinggi >= 0.80]
pilih = (memenuhi if not memenuhi.empty else kand).sort_values(["macro_f1"], ascending=False).iloc[0]
ambang = float(pilih.ambang)
baris.append(ringkas(f"3. + aturan prioritas (ambang {ambang:.2f})", ukur(p2, kelas, ambang)))

tabel = pd.DataFrame(baris); tabel.round(3).to_csv(ROOT / "reports" / "tabel_sebelum_sesudah.csv", index=False)
print(tabel.round(3).to_string(index=False)); print("\nKandidat ambang:\n", kand.drop(columns='tahap').round(3).to_string(index=False))

# Diagnosis under/overfitting: F1 latih vs validasi (sudah di hasil_cv.csv); simpan ringkasan teks
cvt = pd.read_csv(ROOT / "reports" / "hasil_cv.csv")
cvt["selisih_latih_val"] = (cvt.macro_f1_latih - cvt.macro_f1).round(3)
cvt[["model", "macro_f1_latih", "macro_f1", "selisih_latih_val"]].to_csv(ROOT / "reports" / "diagnosis_fit.csv", index=False)
print("\nDiagnosis:\n", cvt[["model", "macro_f1_latih", "macro_f1", "selisih_latih_val"]].to_string(index=False))

# Simpan model final (dilatih pada seluruh data latih) + ambang
final.fit(X_train, y_train)
(ROOT / "models").mkdir(exist_ok=True)
joblib.dump({"model": final, "fitur": FITUR}, ROOT / "models" / "model_stres.joblib")
(ROOT / "models" / "config.json").write_text(json.dumps(
    {"ambang_tinggi": ambang, "C": C_terbaik, "dipilih_dari": "5-fold CV pada data latih"}, indent=2), encoding="utf-8")
print("\nTersimpan models/model_stres.joblib dan models/config.json (ambang_tinggi =", ambang, ")")
