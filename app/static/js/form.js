// Mengirim jawaban ke POST /screening dan menampilkan hasilnya. Tidak ada data yang disimpan di browser.
const form = document.getElementById("form-skrining");
// Cegah nilai kolom angka berubah tanpa sengaja saat halaman di-scroll dengan mouse/touchpad
form.querySelectorAll("input[type=number]").forEach((el) => {
  el.addEventListener("wheel", () => { if (document.activeElement === el) el.blur(); }, { passive: true });
});
// Penunjuk progres: berapa butir sudah terjawab (IPK kosong dihitung selesai bila semester 1, sesuai aturan form)
const progTeks = document.getElementById("progres-teks");
const progIsi = document.getElementById("progres-isi");
const progBar = progIsi.parentElement;
function hitungProgres() {
  const nama = [...new Set([...form.querySelectorAll("[name]")].map((el) => el.name))];
  const semester = form.elements["semester"] ? form.elements["semester"].value : "";
  let terjawab = 0;
  nama.forEach((n) => {
    const el = form.elements[n];
    const nilai = el instanceof RadioNodeList ? el.value : el.value;
    if (String(nilai).trim() !== "" || (n === "ipk" && semester === "1")) terjawab++;
  });
  progTeks.textContent = terjawab + " dari " + nama.length + " terjawab";
  progIsi.style.width = Math.round((terjawab / nama.length) * 100) + "%";
  progBar.setAttribute("aria-valuenow", terjawab);
}
form.addEventListener("input", hitungProgres);
form.addEventListener("change", hitungProgres);
hitungProgres();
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
    // Kode hanya ditampilkan untuk kategori tinggi (hanya itu yang masuk daftar prioritas konselor)
    const kodeBox = document.getElementById("h-kode-box");
    document.getElementById("h-kode").textContent = j.id_responden || "";
    kodeBox.hidden = !(j.kategori === "tinggi" && j.id_responden);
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