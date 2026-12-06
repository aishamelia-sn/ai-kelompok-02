"""EVALUASI AKHIR: data uji dipakai SATU KALI dengan model final + ambang dari CV.
Menghasilkan: confusion matrix 3x3, metrik, analisis kesalahan, audit jenis kelamin, faktor penting,
k-anonymity, dan reports/model_card.md. Semua angka laporan/slide berasal dari reports/hasil_akhir.json."""
import json
import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import (ConfusionMatrixDisplay, classification_report, confusion_matrix,
                             f1_score, recall_score)
from umum import FITUR, KELAS, ROOT, TARGET, bagi, muat_data

df = muat_data()
X_train, X_test, y_train, y_test = bagi(df)
paket = joblib.load(ROOT / "models" / "model_stres.joblib"); model = paket["model"]
cfg = json.loads((ROOT / "models" / "config.json").read_text()); ambang = cfg["ambang_tinggi"]

proba = model.predict_proba(X_test); kelas = list(model.classes_)
pred = np.array(kelas)[proba.argmax(1)]
pred = np.where(proba[:, kelas.index("tinggi")] >= ambang, "tinggi", pred)
base = DummyClassifier(strategy="most_frequent").fit(X_train, y_train).predict(X_test)
cm = confusion_matrix(y_test, pred, labels=KELAS)
H = {"n_uji": int(len(y_test)), "ambang": ambang,
     "macro_f1": round(f1_score(y_test, pred, average="macro"), 3),
     "recall_tinggi": round(recall_score(y_test, pred, labels=["tinggi"], average="macro"), 3),
     "macro_f1_baseline": round(f1_score(y_test, base, average="macro", zero_division=0), 3),
     "recall_tinggi_baseline": 0.0,
     "n_tinggi": int((y_test == "tinggi").sum()),
     "tinggi_ke_rendah": int(cm[2, 0]), "tinggi_ke_sedang": int(cm[2, 1]), "tinggi_benar": int(cm[2, 2]),
     "cm": cm.tolist()}
print("Confusion matrix [rendah, sedang, tinggi]:\n", cm)
print(classification_report(y_test, pred, labels=KELAS, digits=3, zero_division=0))
pd.DataFrame(classification_report(y_test, pred, labels=KELAS, output_dict=True, zero_division=0)).T.round(3).to_csv(ROOT / "reports" / "laporan_per_kelas.csv")

fig, ax = plt.subplots(figsize=(5, 4.2))
ConfusionMatrixDisplay.from_predictions(y_test, pred, labels=KELAS, ax=ax, cmap="Blues", colorbar=False)
ax.set_title("Confusion matrix 3×3 pada data uji"); fig.tight_layout()
fig.savefig(ROOT / "reports" / "figures" / "cm_uji.png", dpi=300)

# Analisis kesalahan: profil 'tinggi' yang terlewat vs yang terdeteksi
d = X_test.copy(); d["aktual"] = y_test; d["pred"] = pred
profil = d[d.aktual == "tinggi"].assign(status=lambda t: np.where(t.pred == "tinggi", "terdeteksi", "terlewat")).groupby("status")[FITUR].mean().round(2)
profil.to_csv(ROOT / "reports" / "profil_tinggi_terlewat.csv"); print("\nProfil tinggi:\n", profil)
pasangan = pd.crosstab(d.aktual, d.pred).reindex(index=KELAS, columns=KELAS, fill_value=0)
salah = {f"{a}->{p}": int(pasangan.loc[a, p]) for a in KELAS for p in KELAS if a != p}
H["pasangan_tertukar"] = dict(sorted(salah.items(), key=lambda kv: -kv[1])); print("Pasangan tertukar:", H["pasangan_tertukar"])

# RQ2: faktor paling berkaitan dengan risiko tinggi (koefisien terstandar kelas 'tinggi' + permutation importance di data latih)
lrm = model.named_steps["logisticregression"]
koef = pd.Series(lrm.coef_[kelas.index("tinggi")], index=FITUR).sort_values(key=abs, ascending=False)
pi = permutation_importance(model, X_train, y_train, scoring="f1_macro", n_repeats=20, random_state=42)
imp = pd.DataFrame({"koef_tinggi": koef.round(3), "perm_importance": pd.Series(pi.importances_mean, index=FITUR).round(3)}).sort_values("perm_importance", ascending=False)
imp.to_csv(ROOT / "reports" / "faktor_penting.csv"); print("\nFaktor:\n", imp)
fig, ax = plt.subplots(figsize=(6, 3.8)); imp.perm_importance[::-1].plot.barh(ax=ax, color="#3b6ea5")
ax.set_xlabel("Penurunan macro F1 bila fitur diacak"); ax.set_title("Faktor yang paling memengaruhi prediksi"); fig.tight_layout()
fig.savefig(ROOT / "reports" / "figures" / "faktor_penting.png", dpi=300)

# Audit per jenis kelamin (jenis_kelamin hanya untuk audit, bukan fitur)
jk = df.loc[X_test.index, "jenis_kelamin"]; rows = []
for g in ["L", "P"]:
    m = (jk == g).values; yt, pp = y_test.values[m], pred[m]
    pos = yt == "tinggi"
    rows.append({"kelompok": g, "n": int(m.sum()), "n_tinggi": int(pos.sum()),
                 "recall_tinggi": round(float((pp[pos] == "tinggi").mean()), 3) if pos.sum() else np.nan,
                 "tinggi_ke_rendah": int(((yt == "tinggi") & (pp == "rendah")).sum()),
                 "selection_rate_tinggi": round(float((pp == "tinggi").mean()), 3),
                 "macro_f1": round(f1_score(yt, pp, average="macro"), 3)})
aud = pd.DataFrame(rows).set_index("kelompok"); aud.to_csv(ROOT / "reports" / "audit_jenis_kelamin.csv"); print("\nAudit JK:\n", aud)
H["audit_jk"] = aud.reset_index().to_dict("records")
H["eod_recall_tinggi_P_minus_L"] = round(float(aud.loc["P", "recall_tinggi"] - aud.loc["L", "recall_tinggi"]), 3)

# Privasi: k-anonymity pada kuasi-identifier (jenis kelamin, semester, beban SKS dalam rentang)
q = df[["jenis_kelamin", "semester"]].copy(); q["sks_rentang"] = pd.cut(df.beban_sks, [11, 16, 20, 24], labels=["12-16", "17-20", "21-24"])
H["k_anonymity"] = {"mentah_jk_semester_sks": int(df.groupby(["jenis_kelamin", "semester", "beban_sks"]).size().min()),
                    "dengan_rentang_sks": int(q.groupby(["jenis_kelamin", "semester", "sks_rentang"], observed=True).size().min())}
print("k-anonymity:", H["k_anonymity"])

json.dump(H, open(ROOT / "reports" / "hasil_akhir.json", "w"), indent=2, ensure_ascii=False)
k = lambda x: f"{x:.3f}".replace(".", ",")
(ROOT / "reports" / "model_card.md").write_text(f"""# Model Card: Klasifikasi Tingkat Risiko Stres Mahasiswa (rendah / sedang / tinggi)

## Detail Model
- Algoritma: Logistic Regression (class_weight='balanced', C={cfg['C']}) dalam Pipeline StandardScaler
- Fitur: {', '.join(FITUR)} (jenis_kelamin TIDAK dipakai sebagai fitur)
- Aturan keputusan: bila P(tinggi) >= {ambang} maka kategori "tinggi" (ambang dipilih dari 5-fold CV pada data latih)
- Pengembang: [ISI nama kelompok]  | Versi: 1.0

## Tujuan Penggunaan
Membantu konselor memprioritaskan tawaran konseling. Keluaran selalu ditinjau konselor dan mahasiswa berhak menolak.

## Dilarang untuk
Diagnosis, pelabelan mahasiswa, sanksi atau keputusan akademik, dan menampilkan label "tinggi" kepada dosen atau mahasiswa lain.

## Data
- Sintetis (bukan data klinis), 800 responden, seed 2; kelas: rendah 41,9%, sedang 38,9%, tinggi 19,2%
- Tanpa nama/NIM (id_responden acak). k-anonymity jenis kelamin + semester + rentang SKS: k = {H['k_anonymity']['dengan_rentang_sks']}

## Kinerja (data uji {H['n_uji']} responden, dipakai satu kali)
- Macro F1 {k(H['macro_f1'])} (baseline {k(H['macro_f1_baseline'])}); recall kelas tinggi {k(H['recall_tinggi'])} (baseline 0,000)
- Dari {H['n_tinggi']} kasus tinggi: {H['tinggi_benar']} terdeteksi, {H['tinggi_ke_sedang']} diprediksi sedang, {H['tinggi_ke_rendah']} diprediksi rendah

## Analisis Fairness (jenis kelamin)
- Recall tinggi L {aud.loc['L','recall_tinggi']} (n tinggi = {aud.loc['L','n_tinggi']}) vs P {aud.loc['P','recall_tinggi']} (n tinggi = {aud.loc['P','n_tinggi']}); selisih P-L = {H['eod_recall_tinggi_P_minus_L']}
- Jumlah kasus per kelompok kecil, sehingga selisih ini tidak stabil secara statistik

## Batasan dan Risiko
- Data sintetis dari rumus sederhana; hasil tidak berlaku bagi mahasiswa nyata
- Risiko stigma dan salah label; kuesioner gaya hidup bukan alat diagnosis
- [ISI batasan lain]

## Rekomendasi
Uji dengan data kuesioner nyata berizin, audit ulang tiap semester, sediakan saluran keberatan, dan batasi akses daftar prioritas hanya untuk konselor.
""", encoding="utf-8")
print("Tersimpan reports/hasil_akhir.json dan reports/model_card.md")
