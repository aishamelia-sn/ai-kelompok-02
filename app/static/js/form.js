// Mengirim jawaban ke POST /screening dan menampilkan hasilnya. Tidak ada data yang disimpan di browser.
const form = document.getElementById("form-skrining");
// Cegah nilai kolom angka berubah tanpa sengaja saat halaman di-scroll dengan mouse/touchpad
form.querySelectorAll("input[type=number]").forEach((el) => {
  el.addEventListener("wheel", () => { if (document.activeElement === el) el.blur(); }, { passive: true });
});
const galat = document.getElementById("galat");
const hasil = document.getElementById("hasil");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  galat.textContent = "";
  hasil.hidden = true;
  if (!document.getElementById("setuju").checked) {
    galat.textContent = "Centang persetujuan terlebih dahulu.";
    return;
  }
  const data = Object.fromEntries(new FormData(form));
  try {
    const r = await fetch("/screening", {
      method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data),
    });
    const j = await r.json();
    if (!r.ok) {
      galat.textContent = (j.error || "Terjadi kesalahan.") + (j.kontak_konseling ? " Kontak: " + j.kontak_konseling : "");
      return;
    }
    hasil.className = "hasil " + j.kategori;
    document.getElementById("h-kategori").textContent = "Perkiraan kategori: " + j.kategori;
    document.getElementById("h-pesan").textContent = j.pesan;
    document.getElementById("h-proba").textContent = "Probabilitas: " +
      Object.entries(j.probabilitas).map(([k, v]) => k + " " + Math.round(v * 100) + "%").join(", ");
    const cat = document.getElementById("h-catatan");
    cat.textContent = j.catatan || "";
    cat.hidden = !j.catatan;
    document.getElementById("h-disc").textContent = j.disclaimer;
    document.getElementById("h-kontak").innerHTML = "<br>" + j.kontak_konseling.replace(/\\n/g, "<br>");
    hasil.hidden = false;
    hasil.scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (err) {
    galat.textContent = "Tidak dapat menghubungi server. Coba lagi.";
  }
});
