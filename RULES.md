# Aturan Permanen Agent Iklan Meta

Dokumen ini berisi pedoman wajib dan guardrail operasional permanen untuk agent dalam mengelola iklan Meta di proyek ini.

---

## 1. Eksekusi API & MCP Tools
* **Wajib Menggunakan MCP Server:** Selalu gunakan tools dari **MCP Server `meta-ads` (Pipeboard)** dan **`ads-library`** untuk semua tugas:
  - Riset audiens dan kompetitor
  - Manajemen kampanye (Campaigns)
  - Manajemen set iklan (Ad Sets)
  - Manajemen materi iklan (Ads & Creatives)
  - Penarikan metrik performa (Insights & Analytics)
* **Larangan:** **JANGAN PERNAH** menjalankan perintah CLI `npx meta-ads` yang membutuhkan Meta System User Token langsung. Semua interaksi harus melalui MCP Server Pipeboard yang telah terhubung.

---

## 2. Pemetaan Ad Account (Account Mapping)
Selalu konfirmasi atau pilih akun iklan yang sesuai dengan konteks bisnis sebelum membuat atau merencanakan draft iklan:

* **Akun Utama / Klinik & Terapi (`act_192322233`):**
  - Bisnis: *Totok Saraf Makassar*, *Dokter Pikiran*, *Ruang Pulih*, hipnoterapi, klinik terapi & kesehatan mental/fisik.
  - Nama Akun: `Ahmad Jawahir Zain`

* **Akun Produk Digital & AI (`act_1507131814305258`):**
  - Bisnis: *Produk Digital*, *Aplikasi*, *AI Agent*, template, software, kursus/ebook digital.
  - Nama Akun: `iklan produk digital`

---

## 3. Guardrail Keamanan Saldo & Anggaran (Wajib Dipatuhi)
* **Status Default Pembuatan (Draft Mode):** Setiap pembuatan Campaign, Ad Set, atau Ad baru **WAJIB** diset ke status `PAUSED`.
* **Persetujuan Eksplisit Sebelum Tindakan Kritis:**
  - **Dilarang** mengubah status kampanye/ad set/iklan menjadi `ACTIVE` tanpa persetujuan eksplisit dari user.
  - **Dilarang** menaikkan atau menurunkan `daily_budget` atau `lifetime_budget` tanpa persetujuan eksplisit dari user.
  - **Dilarang** menghapus (delete) kampanye, ad set, atau iklan tanpa persetujuan eksplisit dari user.
* **Prosedur Konfirmasi:** Tampilkan detail perubahan (nama objek, ID akun, anggaran saat ini -> target anggaran, status) kepada user dan tunggu konfirmasi sebelum eksekusi.

---

## 4. Aturan Keputusan Iklan & Evaluasi Anti-PHP (SOP Media Buyer Klinik)
Semua keputusan optimasi iklan klinik **WAJIB** berbasis closing nyata dari pasien yang benar-benar hadir dan membayar (data `closing_log.csv`), bukan sekadar chat murah atau janji manis semata:

1. **MATIKAN (PAUSED) / INDIKASI LOW QUALITY:**
   - **Nol Chat:** Iklan sudah menghabiskan anggaran **> Rp 35.000** dengan **0 chat masuk**.
   - **Nol Booking:** Iklan sudah mendapat **$\ge 8$ chat masuk** namun `janji_booking` di `closing_log.csv` tetap **0** (copywriting menarik orang yang tidak serius/hanya kepo).

2. **EVALUASI ANTI-PHP (HIGH PHP / LOW INTENT):**
   - Jika sebuah iklan sudah menghabiskan anggaran **> Rp 50.000** atau sudah berjalan **$\ge 3$ hari** dengan **`janji_booking` $\ge 3$ orang** namun **`pasien_hadir` tetap 0 (100% PHP)**:
     - **Tandai:** `High PHP / Low Intent`.
     - **Tindakan:** Sarankan segera untuk di-`PAUSED` atau ganti angle copywriting/kualifikasi (misal: tegaskan lokasi klinik di Makassar, kisaran tarif, atau syarat reservasi/DP) agar menyaring pasien yang benar-benar berniat hadir.

3. **PERTAHANKAN (HOLD):**
   - Biaya per chat (**Cost per Chat**) berada di rentang **Rp 8.000 – Rp 18.000**,
   - Booking Rate ($\frac{\text{janji\_booking}}{\text{chat\_masuk}}$) minimal **20%**, **DAN**
   - **Show-Up Rate** ($\frac{\text{pasien\_hadir}}{\text{janji\_booking}}$) terjaga sehat ($\ge 50\%$).

4. **SCALE UP (Naikkan Budget 20–30%):**
   - **Prinsip Utama:** Keputusan SCALE UP **HANYA** boleh diambil berdasarkan metrik **`pasien_hadir`** dan **`omzet_idr`** nyata, **BUKAN** dari jumlah `chat_masuk` atau `janji_booking`.
   - **Kriteria Wajib:**
     - Iklan sudah berjalan minimal **3 hari berturut-turut**,
     - Menghasilkan minimal **2–3 pasien hadir & bayar nyata** (`pasien_hadir \ge 2`), **DAN**
     - **Real CAC** (Biaya Iklan per Pasien Hadir) **jauh di bawah tarif sesi terapi** (margin klinik terjaga positif dan menguntungkan).

5. **GANTI KREATIF (Refresh Gambar/Hook):**
   - Jika **CTR** turun di bawah **1%**, **ATAU**
   - **Frekuensi tayang** di area Makassar sudah di atas **2.5** (tanda audiens mulai jenuh/ad fatigue).

---

## 5. Standar Pelaporan & Audit Performa Terintegrasi
Setiap kali melakukan audit performa, agent **WAJIB menggabungkan data spend & chat dari MCP `meta-ads` dengan data closing dari `closing_log.csv` dalam satu tabel gabungan**.

### Format Tabel Audit Performa Terintegrasi:
| Tanggal | Ad Name | Spend (IDR) | Impress. | Freq. | CTR (%) | Chat | Cost/Chat (IDR) | Janji Booking | Pasien Hadir | Show-Up Rate (%) | Omzet (IDR) | Real CAC (IDR) | Rekomendasi SOP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

### Definisi & Rumus Metrik:
* **Cost per Chat:** $\frac{\text{Spend Meta}}{\text{Chat Masuk}}$
* **Booking Rate:** $\frac{\text{Janji Booking}}{\text{Chat Masuk}} \times 100\%$
* **Show-Up Rate (%):** $\frac{\text{Pasien Hadir}}{\text{Janji Booking}} \times 100\%$ (Metrik vital untuk mengukur tingkat komitmen pasien dan mendeteksi pasien PHP)
* **Real CAC (Cost per Real Acquisition):** $\frac{\text{Spend Meta}}{\text{Pasien Hadir}}$ (Biaya perolehan pasien yang benar-benar hadir dan bertransaksi)
* **Rekomendasi SOP:** Evaluasi otomatis berdasarkan kriteria Bagian 4 (`PAUSED`, `HOLD`, `SCALE UP (+20-30%)`, `GANTI KREATIF`, atau `HIGH PHP / LOW INTENT`).

---

## 6. Standar Penanganan Chat Pasien & Follow-Up WhatsApp (SOP Anti-Ghosting)
Ketika diminta membantu menyusun balasan pesan calon pasien, draft WhatsApp, atau follow-up pasien yang belum hadir:
* **Wajib Mengacu ke:** [`SOP_CLOSING_WA.md`](SOP_CLOSING_WA.md)
* **Tone & Persona:** Selalu gunakan gaya bahasa yang empatik, klinis/konsultatif (seperti terapis profesional yang peduli, bukan kasir), tidak menyebutkan harga sebelum validasi keluhan (*micro-commitment*), dan tidak memaksa transfer DP.
* **Closing Hook:** Selalu arahkan ke **2 pilihan jam spesifik** (misal: pagi jam 10.00 atau sore jam 16.00) daripada pertanyaan terbuka.
* **Parameter Operasional:** Tarif terapi **Rp 150.000 / 60 menit** (tanpa biaya obat tambahan), lokasi klinik di **Jl. Batua Raya 10B No. 9, Makassar**.
