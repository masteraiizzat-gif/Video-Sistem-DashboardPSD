# Cara Guna Dashboard PSD — Ringkasan Struktur, Senarai Suntingan (EDL) & Rakaman Tambahan

Akademi & Pusat Rawatan Pak Su Den · Pratonton untuk semakan · 2 Disember 2026

| Perkara | Nilai |
|---|---|
| Rakaman utama (**SRC**) | `Dashboard PSD — Akademi & Pusat Rawatan Pak Su Den - Google Chrome 2026-12-02 14-38-34.mp4` (04:58.7, 1600×852, 120 fps, ada audio) |
| Rujukan fungsi | `Panduan_Sistem_PSD.pdf` (Versi Disember 2026) |
| Salinan kerja | `psd_clean.mp4`: SRC dipotong ke kawasan aplikasi 1600×732 (bar tab, alamat & penanda halaman dibuang), 30 fps, kawasan sensitif dikaburkan. **Timecode sama dengan SRC.** Fail sumber tidak diubah. |
| Format suntingan | 1920×1080, 30 fps, 16:9. Video UI pada skala 1:1 (tiada regangan) dalam tetingkap 1600×732, berlatarkan navy |
| Panjang | **03:09** (sasaran 3:25; dalam julat 3–4 minit) |
| Pratonton | `pratonton_draf_Cara_Guna_Dashboard_PSD.mp4` (render draf Hyperframes) |
| Projek Hyperframes | `hyperframes-preview/` (`index.html`, `compositions/*.html`, `tools/build.py`) |

---

## 1. Semakan rakaman sumber: log tindakan (timecode SRC)

Tanda ≈ bermaksud ketepatan ±0.2 s (dari analisis bingkai).

| SRC masuk–keluar | Tindakan / paparan | Catatan |
|---|---|---|
| 00:00.0–00:16.4 | Dashboard Operasi (mod malam), tiada pergerakan | Tiada audio |
| ≈00:12.0–00:14.5 | Hover carta Jualan Harian → tooltip jualan 1 Dis | Tooltip dikaburkan |
| 00:17.5–00:37.3 | Dialog pembukaan; kursor menunjuk kad | Lihat transkrip §5 |
| ≈00:37.6 / 00:39.0 / 00:40.5 / 00:43.6 | Klik tab **Katalog** → **Gaji** → **Tetapan** → **Dashboard** | Lawatan pantas; Gaji menunjukkan nilai gaji (tidak digunakan) |
| ≈00:51.6–00:53.8 | Klik ikon tema → paparan siang → kembali ke malam | Tidak digunakan |
| ≈01:10.1 | Klik **Rekod Baru** → borang **Transaksi Baru** dibuka (01:10.2) | |
| 01:10.2–01:23.0 | Maklumat Pelanggan (No. Telefon & Nama Pelanggan **kosong**), Tarikh/Masa, Terapis 1 = Pak Su Den | Tiada taipan |
| ≈01:23.2 | Klik **Tambah Terapis 2** → pilihan Terapis 2 ("Tiada") | Tiada terapis kedua dipilih |
| ≈01:27.0–01:29.0 | Skrol ke **Perkhidmatan** | |
| ≈01:29.1 | Klik **Rawatan Utama** ("Pilih rawatan") → senarai *Pilih Perkhidmatan* | |
| 01:29.2–01:49.6 | Semak kategori: Urutan Lelaki & Wanita, Pakej Kombo, Refleksologi, Strok/Angin Ahmar, Bekam & Akupunktur, Pakej Pengantin, Perkhidmatan lain-lain | |
| ≈01:49.7 | Pilih **Urutan Seluruh Badan (1 jam 30 minit)** RM150 → lencana "Kedai −RM50 · Baki RM100"; bawah: **Jumlah RM150 · Kedai RM50 · Baki RM100** | Contoh demo |
| 01:50.5–02:08.0 | Kursor di **Rawatan Kedua** | Tidak dipilih |
| ≈02:11.45 | Klik **Tambah Add-On** → senarai *Add-On 1* | |
| ≈02:11.6–02:19.0 | Skrol senarai Add-On, kemudian ditutup | Tiada Add-On dipilih |
| 02:19.4–02:24.4 | **Kaedah Bayaran**: hover QR/DuitNow, Pindahan Bank, TNG | **Tunai** kekal dipilih |
| 02:24.5–02:33.9 | Skrol ke **Pecahan Keuntungan Kedai**: "Rawatan · Pak Su Den −RM50.00 (tier RM150–RM199.99)"; *Pembahagian untuk gaji pekerja* RM150 / −RM50 / RM100 | |
| ≈02:34.0–02:34.4 | Kursor di atas **Simpan** | **Tiada bukti simpan berjaya** (nama/telefon kosong) |
| ≈02:34.9 | Klik **Batal** → borang ditutup; jumlah dashboard tidak berubah | Tidak digunakan |
| 02:35.0–03:20.0 | Dashboard: dialog tentang kad dan perbandingan dengan Nov (−26.7% dll.); skrol ke Rawatan Popular, Sesi Terapis, Kaedah Bayaran | |
| 03:20.5–04:22 | **Rekod Transaksi**: 1 transaksi sedia ada (02/12/2026 14:17, Urutan Seluruh Badan 1j30m, RM150 QR/DuitNow); ikon Tindakan (resit, edit, padam); butang **Eksport** | **Tiada klik.** Nama & telefon pelanggan dikaburkan |
| ≈04:28.1 | Klik **Katalog** → *Rawatan & Pakej* (63 perkhidmatan, 7 kategori) | |
| 04:30–04:41 | Skrol katalog | Harga katalog dipaparkan |
| ≈04:42.5 | Klik **Urus Katalog** | **Tiada tetingkap PIN** dalam rakaman |
| ≈04:43.5 | Klik **Gaji** → *Form Gaji Pekerja* (Dari/Hingga, Bulan Ini/Bulan Lepas, Google Sheet, PDF Ringkasan) | Nilai gaji dikaburkan |
| ≈04:48.5–04:50.0 | Hover **Slip** (baris pertama) | **Slip tidak dibuka** |
| ≈04:54.4 | Klik **Tetapan** → Senarai Terapis, Kaedah Bayaran | Butang **Simpan Tetapan** tidak kelihatan |
| ≈04:55.5–04:57.0 | Skrol: **PIN Pengurus** (Tukar PIN, nota reset PIN), **Status Sistem** | Baris nota reset PIN dikaburkan |
| 04:57.0–04:58.7 | Kembali ke atas; tamat | |

---

## 2. Struktur video suntingan & EDL

Sumber untuk semua klip: **SRC** (melalui `psd_clean.mp4`, dengan timecode yang sama). "Still" ialah bingkai beku daripada SRC pada timecode yang dinyatakan. Sari kata BM berada di jalur bawah, di luar tetingkap UI, maksimum dua baris.

### 01 · Pembukaan — 00:00.0–00:12.0
| Suntingan | SRC | Di skrin | Overlay | VO |
|---|---|---|---|---|
| 00:00.0–00:02.6 | 01:08.3–01:10.9 | Klik **Rekod Baru**, borang dibuka | Sorotan + label "Rekod Baru", penanda klik (00:01.8), teks "Cara Guna Dashboard PSD" | 00:00.5 "Macam mana nak rekod…" |
| 00:02.6–00:05.2 | 02:30.0–02:32.6 | Zum ke Jumlah · Kedai · Baki | Label "Jumlah · Kedai · Baki" | (sambungan) |
| 00:05.2–00:08.0 | 03:45.0–03:47.8 | Zum ke ikon resit di baris transaksi | Label "Ikon resit"; nota "Contoh rekod sedia ada · butiran pelanggan dikaburkan" | |
| 00:07.8–00:12.0 | — | Kad tajuk: logo + **Cara Guna Dashboard PSD** | Subtajuk "Panduan untuk staf kaunter, terapis & pengurus…" | 00:07.0 "Jom saya tunjuk caranya…" |

*Paparan resit tidak dirakam, jadi pembukaan menunjukkan ikon resit sahaja.*

### 02 · Baca Dashboard Operasi — 00:12.0–00:32.0
| Suntingan | SRC | Di skrin | Overlay | VO |
|---|---|---|---|---|
| 00:12.0–00:21.5 | 00:01.0–00:10.5 | Dashboard; zum perlahan ke baris kad | Sorotan bergilir: Pelanggan (00:15.4) → Jualan Kasar (00:16.4) → Keuntungan Kedai (00:17.4) → Baki Selepas Potongan (00:18.6) | 00:12.8 "Di Dashboard Operasi, kita boleh lihat…" |
| 00:21.5–00:29.5 | 00:15.0–00:23.0 | Zum ke **Kalendar · Pilih Hari** | Sorotan "Pilih Hari" | 00:23.0 "Gunakan pilihan hari…" |
| 00:29.5–00:32.0 | 00:55.0–00:57.5 | Paparan penuh | "Data sebenar · nilai RM dikaburkan" (sepanjang bab) | — |

### 03 · Rekod Satu Transaksi — 00:32.0–01:08.2
| Suntingan | SRC | Di skrin | Overlay | VO |
|---|---|---|---|---|
| 00:32.0–00:44.2 | 01:07.8–01:20.0 | Klik **Rekod Baru** (00:34.3) → *Transaksi Baru*; zum ke Maklumat Pelanggan | Sorotan Rekod Baru; kad "Di telefon: tekan butang +"; sorotan **No. Telefon** & **Nama Pelanggan**; ⚠ tag rakaman tambahan (lihat §3, item 1–2) | 00:32.6, 00:35.0, 00:37.6, 00:40.4 |
| 00:44.2–00:50.6 | 01:20.0–01:26.4 | **Terapis 1**; klik **Tambah Terapis 2** (00:47.4) | Sorotan Terapis 1 → Terapis 2; ⚠ "pilih terapis bagi setiap item" | 00:44.8 "Jika rawatan dibuat oleh dua terapis…" |
| 00:50.6–00:52.8 | 01:28.4–01:30.6 | Klik **Rawatan Utama** (00:51.3) → senarai perkhidmatan | Sorotan "Rawatan Utama" | 00:51.0 "Pilih Rawatan Utama." |
| 00:52.8–00:55.2 | 01:48.6–01:51.0 | Pilih *Urutan Seluruh Badan (1 jam 30 minit)* RM150 | Sorotan baris Rawatan Utama | |
| 00:55.2–00:57.2 | 01:51.0–01:53.0 | Medan **Rawatan Kedua** | Sorotan "Rawatan Kedua" | 00:55.4 "Masukkan Rawatan Kedua atau Add-On…" |
| 00:57.2–00:59.8 | 02:10.9–02:13.5 | Klik **Tambah Add-On** (00:57.75) → senarai Add-On | Nota "Senarai Add-On dibuka · tiada Add-On dipilih dalam rakaman" | |
| 00:59.8–01:04.8 | 02:19.4–02:24.4 | **Kaedah Bayaran**: Tunai · QR/DuitNow · Pindahan Bank · TNG | Sorotan "Kaedah Bayaran" | 01:00.4 "Kemudian pilih kaedah bayaran…" |
| 01:04.8–01:08.2 | still 02:24.0 | Tahan | | |

### 04 · Semak Kiraan dan Simpan — 01:08.2–01:48.7
| Suntingan | SRC | Di skrin | Overlay | VO |
|---|---|---|---|---|
| 01:08.2–01:17.7 | 02:24.4–02:33.9 | Zum ke bar bawah, kemudian skrol ke **Pecahan Keuntungan Kedai** | Sorotan "Jumlah · Kedai · Baki" (3 s tahan); kad "Contoh rawatan biasa: Jumlah RM150 · Kedai RM50 · Baki RM100 · Tier RM150 → kedai RM50" | 01:08.6, 01:12.2 |
| 01:17.7–01:44.0 | still 02:33.9 | Tahan pada pecahan; zum perlahan | Sorotan Pecahan; kad **Peraturan keuntungan kedai (Panduan Disember 2026)**: 5 baris muncul ikut VO (Utama + Kedua dijumlahkan · Add-On satu persatu · Outcall RM20/tempahan · Sihir & Santau, Kursus Urutan RM0 · Caj tetap amaun tetap, cth. RM10) | 01:21.8, 01:29.6, 01:36.5 |
| 01:44.0–01:44.45 | 02:33.9–02:34.35 | Kursor bergerak ke **Simpan** | | 01:44.4 "Selepas semuanya betul, tekan Simpan." |
| 01:44.45–01:48.7 | still 02:34.3 | Tahan pada **Simpan** | Sorotan + penanda klik (01:45.1); ⚠ "Simpan berjaya & rekod baru muncul" | |

*Momen semakan dipaparkan sebelum Simpan, dengan tahanan ±4 s pada bar Jumlah/Kedai/Baki dan ±26 s pada pecahan.*

### 05 · Keluarkan Resit — 01:48.7–02:03.7
| Suntingan | SRC | Di skrin | Overlay | VO |
|---|---|---|---|---|
| 01:48.7–02:03.7 | 03:25.0–03:40.0 | Rekod Transaksi → zum ke lajur **Tindakan** | Sorotan "Transaksi tersimpan" → "Ikon resit"; kad "Pilihan resit: Cetak sebagai PDF · Hantar melalui WhatsApp"; nota privasi; ⚠ paparan resit | 01:49.1, 01:55.5 |

### 06 · Slip Gaji dan Laporan — 02:03.7–02:27.7
| Suntingan | SRC | Di skrin | Overlay | VO |
|---|---|---|---|---|
| 02:03.7–02:04.35 | 04:42.9–04:43.55 | Kursor ke tab **Gaji** | Penanda klik (02:04.25) | 02:04.1 |
| 02:04.35–02:06.1 | still 04:44.4 | *Form Gaji Pekerja* | Sorotan tab Gaji; "Nilai gaji dikaburkan" | |
| 02:06.1–02:12.0 | 04:47.3–04:53.2 | Dari/Hingga, Bulan Ini/Bulan Lepas; hover **Slip** | Sorotan "Pilih tempoh" → "Slip" | 02:10.4 |
| 02:12.0–02:20.7 | still 04:49.4 | Tahan; lajur Status "Belum disimpan" | Kad "Urusan slip gaji: 1 Buka Slip · 2 Isi elaun/potongan · 3 Simpan Gaji · 4 Cetak/PDF"; ⚠ | 02:16.9 |
| 02:20.7–02:27.7 | 03:50.0–03:57.0 | Zum ke butang **Eksport** | Kad "Eksport laporan: Google Sheet · Excel · PDF"; ⚠ menu Eksport | 02:20.7 |

### 07 · Katalog dan Tetapan Pengurus — 02:27.7–02:45.7
| Suntingan | SRC | Di skrin | Overlay | VO |
|---|---|---|---|---|
| 02:27.7–02:30.55 | 04:28.15–04:31.0 | *Rawatan & Pakej* | Sorotan tab Katalog | 02:28.1 |
| 02:30.55–02:33.5 | 04:42.0–04:43.0, still 04:42.9 | Klik **Urus Katalog** (02:31.05) | Sorotan; ⚠ PIN & borang Urus Katalog | |
| 02:33.5–02:38.3 | still 04:57.6 | **Tetapan**: Senarai Terapis, Kaedah Bayaran | Penanda klik tab Tetapan; sorotan bergilir; ⚠ butang Simpan Tetapan | 02:33.5 |
| 02:38.3–02:45.7 | still 04:56.3 | Panel **PIN Pengurus** ("PIN pengurus diperlukan untuk mengubah katalog, harga, senarai terapis dan kaedah bayaran.") | Nota "Nombor PIN & proses reset tidak dipaparkan"; kad "Kemas kini harga tidak mengubah transaksi lama" | 02:38.4, 02:41.2 |

### 08 · Kelebihan dan Penutup — 02:45.7–03:09.2
| Suntingan | Di skrin | VO |
|---|---|---|
| 02:46.6 / 02:48.9 / 02:51.3 | Tiga frasa: "Rekod lebih tersusun" · "Kiraan kedai dan baki mudah disemak" · "Resit, slip gaji dan laporan mudah disediakan" | 02:46.3, 02:54.5 |
| 03:02.5–03:09.2 | Logo Pak Su Den (diambil daripada rakaman) + **Dashboard PSD · Bukan Sekadar Rawatan** | 03:02.8 |

---

## 3. Bahagian yang memerlukan rakaman tambahan

Langkah di bawah dihuraikan dalam VO atau Panduan tetapi **tidak ada** dalam rakaman. Dalam pratonton, setiap satu ditandakan dengan tag ⚠ ambar. Saya tidak mereka sebarang paparan.

| # | Bab | Langkah yang perlu dirakam | Sebab |
|---|---|---|---|
| 1 | 03 | Taip **No. Telefon** pelanggan **demo**; sistem kenal pasti pelanggan tetap dan isi nama secara automatik | Medan kosong dalam rakaman |
| 2 | 03 | Paparan telefon: butang **+** untuk Rekod Baru | Tiada rakaman mudah alih |
| 3 | 03 | Pilih **Terapis 2**, kemudian pilih terapis bagi setiap item | Terapis 2 kekal "Tiada" |
| 4 | 03 | *(Pilihan)* Pilih Rawatan Kedua / Add-On sebenar dan tunjuk kesannya pada Kedai/Baki | Hanya dibuka, tidak dipilih |
| 5 | 04 | Klik **Simpan** yang berjaya → notifikasi → rekod baru muncul dalam Rekod Transaksi | Hanya hover Simpan, kemudian **Batal** |
| 6 | 05 | Ikon resit → paparan resit → **Cetak/PDF** dan **WhatsApp** | Tiada klik |
| 7 | 06 | **Slip** → isi elaun/potongan → **Simpan Gaji** → **Cetak/PDF** | Slip tidak dibuka |
| 8 | 06 | Menu **Eksport** → Google Sheet / Excel / PDF | Menu tidak dibuka |
| 9 | 07 | **Urus Katalog** → tetingkap PIN (digit disembunyikan) → Tambah/Edit perkhidmatan | Tiada tetingkap PIN |
| 10 | 07 | **Tetapan** → tambah/nyahaktif → **Simpan Tetapan** (dengan PIN) | Butang tidak kelihatan |
| 11 | Pilihan | Luar talian (rekod tersimpan dalam peranti), **Arkib**, **Log** | Untuk versi latihan pengurus |

**Cadangan untuk sesi rakaman tambahan:**
- Gunakan pelanggan demo, contohnya "Pelanggan Demo" dengan nombor 012-345 6789, dan pangkalan data salinan.
- Rakam pada 1920×1080 dengan zum pelayar 125% (teks UI dalam rakaman asal kecil).
- Sorok bar penanda halaman, atau rakam dalam tetingkap aplikasi sahaja.
- Padam rekod demo selepas siap; ia akan dipindah ke Arkib.
- Jangan tunjuk nombor PIN.

---

## 4. Samaran data & privasi

| Item | Tindakan |
|---|---|
| Tab pelayar, URL sistem dalaman, penanda halaman, profil | Dibuang (crop y=0–120) sepanjang video, termasuk semasa zum |
| Nilai RM pada kad dashboard, ringkasan di kepala, ringkasan carta, label bar & kalendar, tooltip | Dikaburkan (SRC 00:00–01:09.9) |
| Nama, nombor telefon & avatar pelanggan dalam Rekod Transaksi; amaun Kaedah Bayaran | Dikaburkan (SRC 03:20.4–04:23) |
| Amaun gaji (kad & jadual) | Dikaburkan (SRC 04:44.4 still, 04:47.3–04:53.4) |
| Nota reset PIN dalam Tetapan | Dikaburkan (SRC 04:55.9–04:56.9) |
| Nombor PIN | Tidak pernah dipaparkan dalam rakaman |
| **Masih kelihatan** (sila sahkan): nama terapis/staf; harga katalog; contoh transaksi RM150/RM50/RM100; peratus perbandingan vs Nov; "2,584 transaksi" dalam Status Sistem; nama terapis dalam jadual gaji (tanpa amaun) | Perlu kelulusan pengurus |

---

## 5. Dialog asal (transkrip anggaran)

Rakaman mempunyai suara asal dari 00:17.5 hingga ±03:20 (tiada dialog dari 03:20 hingga akhir). Pertuturannya spontan dan tidak berskrip, dan transkripsi automatik (Whisper) berkeyakinan rendah. Atas sebab itu, **dialog asal tidak digunakan**. Skrip VO digunakan supaya tiada dua suara bertindih. Ringkasan maksud (perlu disemak oleh orang yang mendengar):

| SRC | Maksud yang didengar (anggaran) |
|---|---|
| 00:17.5–00:31.8 | "Okay, assalamualaikum… dashboard Pak Su Den untuk database, untuk report, untuk rekod." |
| 00:31.8–00:46.5 | "Jadi ini dashboard operasi… ada Dashboard, ada Katalog, ada Gaji, ada Tetapan — tetapan ni maksudnya setting." |
| 00:49.4–00:59.8 | "Yang ini untuk paparan siang atau malam… tak ubah apa-apa. Contoh, ini dashboard untuk hari ini." |
| 01:01.3–01:12.0 | "Mengenai Rekod Baru… contoh ada customer dah habis buat rawatan, boleh tekan kat sini." |
| 01:12.0–01:25.0 | "Masukkan nombor telefon, nama… terapis siapa. Kalau satu pesakit satu terapis… kalau satu pesakit dua terapis, boleh tambah dekat sini." |
| 01:27.5–01:46.0 | "Perkhidmatan apa yang dilakukan, boleh scroll — urutan lelaki & wanita, pakej kombo, refleksologi, strok, bekam, pakej, perkhidmatan lain-lain." |
| 01:50.3–02:10.7 | "Kalau ada rawatan kedua, masukkan; kalau tak ada, tak perlu. Rawatan kedua selalunya oleh terapis nombor dua…" |
| 02:10.7–02:18.3 | "Add-On… setiap satu Add-On akan ditolak untuk keuntungan kedai." |
| 02:19.3–02:36.0 | "Bayaran: tunai, QR, bank, TNG… pecahan untuk tengok keuntungan kedai." |
| 02:36.0–03:04.5 | "Dashboard ini tunjuk pelanggan bulanan / mingguan / harian… minus maksudnya penurunan berbanding sebelum." |
| 03:04.5–03:20.2 | "Rawatan popular… sesi terapis… kaedah bayaran — contoh tadi, QR 150." |

---

## 6. Semakan kualiti (pratonton)

- **Turutan klik:** mengikut paparan sebenar: Rekod Baru → Pelanggan → Terapis → Rawatan Utama → Rawatan Kedua/Add-On → Bayaran → Pecahan → Simpan. Satu ayat VO dialih supaya selari dengan turutan ini (lihat Skrip VO). Nama butang dipadankan dengan skrin: *Rekod Baru, Tambah Terapis 2, Rawatan Utama, Rawatan Kedua, Tambah Add-On, Kaedah Bayaran, Pecahan Keuntungan Kedai, Simpan, Batal, Eksport, Slip, Bulan Ini, Urus Katalog, Tetapan, PIN Pengurus*.
- **Contoh kiraan:** RM150 ialah tier RM150–RM199.99, jadi kedai RM50 dan baki RM100. Ini disahkan pada skrin (SRC 02:33.9) dan dalam jadual tier Panduan §4. Peraturan Outcall RM20, Sihir & Santau/Kursus Urutan RM0, Add-On satu persatu dan caj tetap diambil terus daripada Panduan §4.
- **Sebutan:** VO sintetik pratonton menyebut "Dashboard PSD", "Outcall", "Eksport" dan "PDF" dengan kurang tepat. Panduan sebutan untuk juruhebah ada dalam skrip VO.
- **Skrin kecil:**
  - Semua teks overlay ≥28 px pada 1080p.
  - Sari kata 40 px tebal, maksimum dua baris, di jalur bawah dan tidak menutup butang atau jumlah.
  - Zum dibuat pada medan yang diterangkan.
  - `hyperframes check`: lint 0 ralat; kontras 36/36 lulus.
- **Muzik:** pratonton **tiada muzik**, kerana tiada fail muzik berlesen dalam bahan. Untuk versi akhir, tambah muzik instrumental perlahan di bawah VO, kira-kira −20 dB di bawah suara. Kesan klik lembut sudah dimasukkan.
- **VO sintetik:** model Meta MMS-TTS berlesen CC-BY-NC 4.0, jadi hanya sesuai untuk pratonton dalaman. Gantikan dengan rakaman juruhebah lelaki, atau suara Pak Su Den jika beliau membekalkan rakaman atau memberi kebenaran.
- **Logo:** diambil daripada rakaman (resolusi rendah, dibesarkan 4×). Bekalkan fail logo asal untuk render akhir.

---

## 7. Fail penghantaran

| Fail | Kegunaan |
|---|---|
| `pratonton_draf_Cara_Guna_Dashboard_PSD.mp4` | Pratonton untuk kelulusan (draf, bukan render akhir) |
| `02_Skrip_VO_Akhir.md` | Skrip VO dengan timecode dan panduan sebutan |
| `sarikata_BM.srt` | Sari kata BM, selari dengan VO pratonton (kemas kini selepas VO sebenar dirakam) |
| `edl.json` | Senarai suntingan dalam bentuk mesin (masa suntingan ↔ masa SRC) |
| `../hyperframes-preview/` | Projek Hyperframes. Jalankan `python3 tools/build.py`, kemudian `npx hyperframes preview` / `render` |
