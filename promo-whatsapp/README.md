# Promo WhatsApp — Dashboard PSD (9:16, 30 s)

- **Sasaran:** pemilik pusat rawatan, spa atau klinik lain (jualan sistem).
- **Jalan cerita:** A, "Hujung hari di kaunter" (sebelum → selepas).
- **Format:** 1080×1920, 30 fps, 30 s, tanpa VO. Teks besar menyampaikan mesej kerana Status WhatsApp selalunya ditonton tanpa bunyi. Muzik dan SFX disintesis sendiri (`tools/music.py`), jadi tiada isu lesen.

## Rentak (120 BPM, potongan ikut rentak)

| Masa | Babak | Isi |
|---|---|---|
| 0–6 s | **Malam di kaunter** | Jam 21:30 → 23:06. Resit bertimbun, kalkulator "ERR", "Kedai dapat berapa? / Terapis dapat berapa? / Kira semula… lagi." |
| 6–8 s | **Pendedahan** | Resit bertukar menjadi butang **+ Rekod Baru**, "Biar sistem yang kira.", **Dashboard PSD** |
| 8–12.6 s | **Langkah 1–2** | UI sebenar: klik Rekod Baru (SRC 01:09.6–01:11.6); pilih rawatan (SRC 01:47.55–01:50.15) |
| 12.6–20 s | **Kemuncak** | Bar Jumlah/Kedai/Baki sebenar (SRC 01:50.8); **RM150** terbelah kepada **Kedai RM50** dan **Baki RM100**; Pecahan Keuntungan Kedai (SRC 02:33.9) |
| 20–23 s | **Resit · Slip gaji · Laporan** | SRC 03:45, 04:49.4, 03:50 (zum dekat) |
| 23–30 s | **Penutup** | "21:30 ✓ Kaunter tutup tepat masa.", logo, butang CTA, baris bukti |

## Sumber setiap dakwaan

| Dakwaan | Sumber |
|---|---|
| RM150 → kedai RM50 → baki RM100 (tier RM150) | Skrin sebenar (SRC 01:49.7, 02:33.9) + jadual tier Panduan §4 |
| Harga resit dalam babak "malam" (A06 RM150, A04 RM75, A02 RM40, A01 RM30) | Katalog sebenar (SRC 04:30) |
| 63 perkhidmatan dari katalog | Skrin Katalog & Status Sistem |
| Di kaunter atau di telefon | Panduan §3 (butang + di telefon) |
| Resit PDF · WhatsApp | Panduan §3 (*paparan resit tidak dirakam*) |
| Slip gaji: elaun · potongan · cetak | Panduan §3 + skrin Gaji (*slip tidak dibuka dalam rakaman*) |
| Laporan Excel · Google Sheet · PDF | Panduan §3 + butang Eksport / Google Sheet / PDF Ringkasan |
| Pecahan gaji terapis | Skrin "Pembahagian untuk gaji pekerja" |

Babak "malam" ialah lakaran ilustrasi (resit, kalkulator, jam), bukan rakaman. Semua UI dalam promo ialah rakaman sebenar, dengan data sensitif dikaburkan.

## Perlu disahkan sebelum dikongsi

1. **No. WhatsApp untuk CTA.** Pembolehubah `phone` dalam `tools/build.py` (`s_tutup`) atau panel Variables dalam Studio. Nilai lalai ialah `[No. WhatsApp anda]`.
2. **Kebenaran Pak Su Den.** Diperlukan kerana UI memaparkan nama "Pusat Rawatan Pak Su Den", nama terapis, dan baris bukti "Kini digunakan di Akademi & Pusat Rawatan Pak Su Den". Jika tiada kebenaran, kosongkan pembolehubah `proof` dan rakam semula UI menggunakan nama pusat demo.
3. **Nama produk.** "Dashboard PSD" ialah nama sistem untuk Pak Su Den. Untuk jualan kepada pusat lain, anda mungkin mahu nama produk yang lain.

## Bina semula

```bash
python3 tools/music.py assets/audio
```

```bash
python3 tools/build.py
```

```bash
npx hyperframes render -o ../deliverables/Promo_Dashboard_PSD_9x16.mp4
```

Fail media (`assets/`) tidak disimpan dalam repo awam. Lihat `../hyperframes-preview/README.md` untuk cara menghasilkan `psd_clean.mp4` dan bingkai beku.
