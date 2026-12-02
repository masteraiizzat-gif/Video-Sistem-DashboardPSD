# Pratonton Hyperframes — Cara Guna Dashboard PSD

Fail media **tidak** disimpan dalam repo ini kerana repo ini awam. Bina semula `assets/` secara tempatan:

1. `assets/psd_clean.mp4`: letak rakaman asal di `<DIR>/src/raw.mp4`, kemudian jalankan `python3 tools/clean.py <DIR>`.
   - Ia memotong bar pelayar (1600×732 dari y=120), menukar ke 30 fps dan mengaburkan kawasan sensitif.
   - Hasilnya ditulis ke `<DIR>/psd_clean.mp4`. Salin fail itu ke `assets/`.
2. `assets/stills/*.png`: bingkai beku daripada `psd_clean.mp4` pada timecode SRC yang disenaraikan dalam `../deliverables/01_…md` §2.
   - `gaji_top.png` diambil daripada SRC 04:44.4, dengan kad gaji dan lajur wang dikaburkan.
   - `logo.png` ialah potongan logo dari SRC 00:05.
3. `assets/vo/*.wav` dan `meta.json`: jalankan `python3 tools/tts.py <DIR> 0.8`. Ia memerlukan `torch`, `transformers` dan model `facebook/mms-tts-zlm`, dan menulis ke `<DIR>/vo/`.
   - Ini VO sintetik untuk pratonton sahaja. Gantikan dengan rakaman sebenar, menggunakan nama fail yang sama, dan kemas kini `meta.json` (tempoh setiap ayat).
4. `assets/gsap.min.js` (daripada pakej npm `gsap@3`) dan `assets/sfx/click.wav`.

Kemudian jalankan:

```bash
python3 tools/build.py
```

```bash
npx hyperframes check
```

```bash
npx hyperframes render -q draft -o ../deliverables/pratonton.mp4
```

Semua masa bab, klip sumber, sorotan dan tag ditetapkan dalam `SCENES` dalam `tools/build.py`. Teks VO dan sari kata datang daripada `tools/script.json`.
