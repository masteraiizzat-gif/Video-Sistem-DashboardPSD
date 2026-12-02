#!/usr/bin/env python3
"""Penjana projek Hyperframes untuk pratonton "Cara Guna Dashboard PSD".

Semua masa sumber (src) merujuk kepada rakaman asal
"Dashboard PSD — Akademi & Pusat Rawatan Pak Su Den - Google Chrome 2026-12-02 14-38-34.mp4".
assets/psd_clean.mp4 ialah salinan kerja: bar pelayar dipotong (crop 1600x732 dari y=120),
30 fps, kawasan sensitif dikaburkan. Koordinat rect = piksel dalam bingkai 1600x732 itu.

Jalankan:  python3 tools/build.py   (dari folder hyperframes-preview)
"""
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
VO_META = json.load(open(os.path.join(PROJ, "assets/vo/meta.json"), encoding="utf-8"))
VO = {(m["sec"], m["i"]): m for m in VO_META}

W, H = 1600, 732            # tetingkap video (saiz asli, tanpa skala)
WIN_X, WIN_Y = 160, 104     # kedudukan tetingkap dalam bingkai 1920x1080

R = {  # kawasan UI (koordinat 1600x732)
    "rekod_baru": (1330, 22, 120, 40),
    "kpi_row": (137, 230, 1312, 156),
    "kpi_pel": (137, 230, 316, 156), "kpi_jual": (469, 230, 316, 156),
    "kpi_untung": (801, 230, 316, 156), "kpi_baki": (1133, 230, 316, 156),
    "chart": (137, 405, 822, 327), "kalendar": (979, 405, 470, 327),
    "m_telefon": (395, 198, 391, 45), "m_nama": (800, 198, 390, 45),
    "m_pelanggan": (380, 140, 830, 120),
    "m_t1": (396, 380, 389, 191), "m_t2": (801, 380, 389, 91), "m_terapis": (380, 340, 830, 240),
    "m_utama_dd": (408, 377, 562, 42), "m_perkh": (380, 280, 830, 300),
    "m_utama": (396, 337, 794, 108), "m_kedua": (396, 349, 794, 106),
    "m_bayar": (395, 316, 461, 38), "m_bayar_zone": (380, 250, 830, 200),
    "footer": (385, 642, 330, 54), "footer_zone": (380, 630, 830, 75),
    "pecahan": (396, 395, 794, 215), "simpan": (1083, 646, 107, 44),
    "t_section": (138, 398, 1310, 232), "t_row": (138, 520, 1310, 66),
    "t_tindakan": (1300, 528, 140, 50), "t_resit": (1308, 535, 36, 36),
    "eksport": (1261, 422, 118, 40), "t_toolbar": (940, 410, 500, 64),
    "g_tab": (840, 20, 80, 44), "g_title": (137, 110, 900, 80), "g_btns": (1167, 149, 282, 40),
    "g_tarikh": (150, 92, 437, 40), "g_tarikh_zone": (137, 80, 1312, 220),
    "g_slip": (1356, 447, 68, 36), "g_status": (1188, 452, 116, 28), "g_table": (138, 395, 1310, 337),
    "k_tab": (700, 20, 130, 44), "k_urus": (1323, 148, 126, 40), "k_head": (137, 100, 1312, 110),
    "s_tab": (922, 20, 104, 44), "s_terapis": (137, 230, 646, 502), "s_bayar": (803, 230, 646, 366),
    "s_pin": (137, 456, 646, 205),
    "drift_r": (300, 0, 1300, 732), "drift_r2": (380, 40, 1180, 650),
}


def focus(rect, pad=1.18, smax=2.0):
    if rect is None:
        return dict(x=0, y=0, scale=1)
    x, y, w, h = rect
    s = max(1.0, min(W / (w * pad), H / (h * pad), smax))
    tx = W / 2 - (x + w / 2) * s
    ty = H / 2 - (y + h / 2) * s
    tx = min(0, max(W - W * s, tx))
    ty = min(0, max(H - H * s, ty))
    return dict(x=round(tx, 1), y=round(ty, 1), scale=round(s, 3))


# ---------------------------------------------------------------------------
# Spesifikasi bab. media: ("v", src_mula, mula_tempatan, tempoh) | ("i", fail, mula, tempoh)
# vo: (indeks ayat dalam script.json, mula tempatan)
# ---------------------------------------------------------------------------
SCENES = [
    dict(id="intro", num="01", title="Pembukaan", dur=12.0,
         media=[("v", 68.3, 0.0, 2.6), ("v", 150.0, 2.6, 2.6), ("v", 225.0, 5.2, 2.8)],
         vo=[(0, 0.5), (1, 7.0)],
         cam=[(0.0, None, 0.01), (2.6, "footer_zone", 0.01), (5.2, "t_tindakan", 0.01)],
         hl=[(0.2, 2.5, "rekod_baru", "Rekod Baru"), (2.8, 5.1, "footer", "Jumlah · Kedai · Baki"),
             (5.4, 7.9, "t_resit", "Ikon resit")],
         rings=[(1.8, 1389, 42)],
         tags=[(5.3, 7.9, "info", "Contoh rekod sedia ada · butiran pelanggan dikaburkan")],
         cards=[], kind="intro"),
    dict(id="dash", num="02", title="Baca Dashboard Operasi", dur=20.0,
         media=[("v", 1.0, 0.0, 9.5), ("v", 15.0, 9.5, 8.0), ("v", 55.0, 17.5, 2.5)],
         vo=[(0, 0.8), (1, 11.0)],
         cam=[(1.4, "kpi_row", 0.9), (8.6, None, 0.9), (10.4, "kalendar", 1.0), (15.2, None, 1.0)],
         hl=[(3.4, 4.4, "kpi_pel", "Pelanggan"), (4.4, 5.4, "kpi_jual", "Jualan Kasar"),
             (5.4, 6.6, "kpi_untung", "Keuntungan Kedai"), (6.6, 8.5, "kpi_baki", "Baki Selepas Potongan"),
             (11.2, 15.0, "kalendar", "Pilih Hari")],
         rings=[], tags=[(0.4, 20.0, "info", "Data sebenar · nilai RM dikaburkan")], cards=[]),
    dict(id="rekod", num="03", title="Rekod Satu Transaksi", dur=36.2,
         media=[("v", 67.8, 0.0, 12.2), ("v", 80.0, 12.2, 6.4), ("v", 88.4, 18.6, 2.2),
                ("v", 108.6, 20.8, 2.4), ("v", 111.0, 23.2, 2.0), ("v", 130.9, 25.2, 2.6),
                ("v", 139.4, 27.8, 5.0), ("i", "rekod_bayar", 32.8, 3.4)],
         vo=[(0, 0.6), (1, 3.0), (2, 5.6), (3, 8.4), (6, 12.8), (4, 19.0), (5, 23.4), (7, 28.4)],
         cam=[(5.4, "m_pelanggan", 0.8), (12.2, "m_terapis", 0.01), (18.6, "m_perkh", 0.01),
              (20.8, "m_perkh", 0.01), (25.2, None, 0.01), (27.8, "m_bayar_zone", 0.01)],
         hl=[(0.4, 2.4, "rekod_baru", "Rekod Baru"), (5.9, 8.3, "m_telefon", "No. Telefon"),
             (8.5, 12.1, "m_nama", "Nama Pelanggan"), (12.9, 15.3, "m_t1", "Terapis 1"),
             (15.5, 18.5, "m_t2", "Terapis 2"), (18.7, 19.45, "m_utama_dd", "Rawatan Utama"),
             (22.3, 23.1, "m_utama", "Rawatan Utama"), (23.4, 25.1, "m_kedua", "Rawatan Kedua"),
             (28.6, 36.1, "m_bayar", "Kaedah Bayaran")],
         rings=[(2.3, 1389, 42), (15.4, 995, 437), (19.3, 600, 397), (25.75, 1020, 385)],
         tags=[(3.0, 5.4, "warn", "Perlu rakaman tambahan: butang + pada telefon"),
               (5.9, 8.3, "warn", "Perlu rakaman tambahan: taip no. telefon (data demo)"),
               (8.5, 12.1, "warn", "Perlu rakaman tambahan: pelanggan tetap dikenal pasti"),
               (16.0, 18.5, "warn", "Perlu rakaman tambahan: pilih terapis bagi setiap item"),
               (26.0, 27.7, "info", "Senarai Add-On dibuka · tiada Add-On dipilih dalam rakaman")],
         cards=[dict(t0=3.0, t1=5.4, side="left", head="Di telefon",
                     items=[(3.1, "Tekan butang <b>+</b> untuk rekod baru")])]),
    dict(id="semak", num="04", title="Semak Kiraan dan Simpan", dur=40.5,
         media=[("v", 144.4, 0.0, 9.5), ("i", "semak_hold", 9.5, 26.3), ("v", 153.9, 35.8, 0.45),
                ("i", "semak_simpan", 36.25, 4.25)],
         vo=[(0, 0.4), (1, 4.0), (2, 13.6), (3, 21.4), (4, 28.3), (5, 36.2)],
         cam=[(0.3, "footer_zone", 0.8), (3.8, None, 0.8), (9.6, "pecahan", 3.2, 1.6, 1.25),
              (13.4, "drift_r", 1.2, 1.0), (21.0, "drift_r2", 14.0, 1.0), (35.8, None, 0.01)],
         hl=[(0.5, 3.7, "footer", "Jumlah · Kedai · Baki"), (9.6, 13.2, "pecahan", "Pecahan Keuntungan Kedai"),
             (36.3, 40.4, "simpan", "Simpan")],
         rings=[(36.9, 1136, 668)],
         tags=[(36.9, 40.5, "warn", "Perlu rakaman tambahan: Simpan berjaya & rekod baru muncul")],
         cards=[dict(t0=4.2, t1=13.3, side="right", head="Contoh rawatan biasa",
                     items=[(4.6, "Jumlah <b>RM150</b>"), (7.0, "Kedai <b>RM50</b>"), (9.4, "Baki <b>RM100</b>"),
                            (11.0, "<small>Tier RM150 → kedai RM50</small>")]),
                dict(t0=13.5, t1=35.7, side="center", head="Peraturan keuntungan kedai (Panduan Disember 2026)",
                     items=[(13.8, "Rawatan Utama + Kedua (terapis sama): dijumlahkan, ikut tier"),
                            (17.6, "Setiap Add-On: ikut tier, satu persatu"),
                            (21.6, "Outcall: <b>RM20</b> sekali bagi setiap tempahan"),
                            (28.5, "Sihir &amp; Santau, Kursus Urutan: harga manual, kedai <b>RM0</b>"),
                            (33.0, "<small>Caj tetap: amaun tetap setiap item (cth. RM10)</small>")])]),
    dict(id="resit", num="05", title="Keluarkan Resit", dur=15.0,
         media=[("v", 205.0, 0.0, 15.0)],
         vo=[(0, 0.4), (1, 6.8)],
         cam=[(0.3, "t_section", 0.9), (2.4, "t_tindakan", 1.0), (11.0, "t_section", 1.0)],
         hl=[(0.8, 2.3, "t_row", "Transaksi tersimpan"), (3.4, 10.8, "t_resit", "Ikon resit")],
         rings=[],
         tags=[(0.3, 15.0, "info", "Contoh rekod sedia ada · nama & telefon pelanggan dikaburkan"),
               (6.8, 15.0, "warn", "Perlu rakaman tambahan: paparan resit, Cetak/PDF & WhatsApp")],
         cards=[dict(t0=6.9, t1=15.0, side="leftlow", head="Pilihan resit",
                     items=[(7.6, "Cetak sebagai PDF"), (10.4, "Hantar melalui WhatsApp kepada pelanggan")])]),
    dict(id="gaji", num="06", title="Slip Gaji dan Laporan", dur=24.0,
         media=[("v", 282.9, 0.0, 0.65), ("i", "gaji_top", 0.65, 1.75), ("v", 287.3, 2.4, 5.9),
                ("i", "gaji_slip", 8.3, 8.7), ("v", 230.0, 17.0, 7.0)],
         vo=[(0, 0.4), (1, 6.7), (2, 13.2), (3, 17.0)],
         cam=[(2.4, "g_tarikh_zone", 0.01), (6.4, None, 0.7), (17.0, "t_toolbar", 0.01)],
         hl=[(0.1, 2.3, "g_tab", "Gaji"), (2.6, 6.3, "g_tarikh", "Pilih tempoh"),
             (6.8, 12.6, "g_slip", "Slip"), (12.7, 16.9, "g_status", "Status"),
             (17.4, 23.9, "eksport", "Eksport")],
         rings=[(0.55, 879, 42)],
         tags=[(0.65, 2.4, "info", "Nilai gaji dikaburkan"), (2.4, 16.9, "info", "Nilai gaji dikaburkan"),
               (6.8, 16.9, "warn", "Perlu rakaman tambahan: Slip → elaun/potongan → Simpan Gaji → Cetak/PDF"),
               (17.4, 24.0, "warn", "Perlu rakaman tambahan: menu Eksport dibuka")],
         cards=[dict(t0=6.8, t1=16.9, side="leftlow", head="Urusan slip gaji",
                     items=[(7.0, "1 · Buka <b>Slip</b>"), (8.6, "2 · Isi elaun / potongan"),
                            (10.6, "3 · Tekan <b>Simpan Gaji</b>"), (13.4, "4 · <b>Cetak / PDF</b>")]),
                dict(t0=17.4, t1=24.0, side="leftlow", head="Eksport laporan",
                     items=[(18.6, "Google Sheet"), (19.6, "Excel"), (20.6, "PDF")])]),
    dict(id="katalog", num="07", title="Katalog dan Tetapan Pengurus", dur=18.0,
         media=[("v", 268.15, 0.0, 2.85), ("v", 282.0, 2.85, 1.0), ("i", "kat_top", 3.85, 1.95),
                ("i", "tet_top", 5.8, 4.8), ("i", "tet_pin", 10.6, 7.4)],
         vo=[(0, 0.4), (1, 5.8), (2, 10.7), (3, 13.5)],
         cam=[],
         hl=[(0.2, 2.8, "k_tab", "Katalog"), (2.9, 5.7, "k_urus", "Urus Katalog"),
             (6.2, 8.4, "s_terapis", "Senarai Terapis"), (8.4, 10.5, "s_bayar", "Kaedah Bayaran"),
             (10.8, 17.9, "s_pin", "PIN Pengurus")],
         rings=[(3.35, 1386, 168), (5.9, 972, 42)],
         tags=[(3.4, 5.7, "warn", "Perlu rakaman tambahan: masukkan PIN & borang Urus Katalog"),
               (6.2, 10.5, "warn", "Perlu rakaman tambahan: butang Simpan Tetapan"),
               (10.8, 18.0, "info", "Nombor PIN & proses reset tidak dipaparkan")],
         cards=[dict(t0=13.5, t1=18.0, side="rightlow", head="Nota pengurus",
                     items=[(13.6, "Kemas kini harga <b>tidak mengubah</b> transaksi lama"),
                            (15.2, "<small>Terapis dinyahaktif kekal dalam rekod &amp; gaji lama</small>")])]),
    dict(id="tutup", num="08", title="Kelebihan dan Penutup", dur=23.5,
         media=[], vo=[(0, 0.6), (1, 8.8), (2, 17.1)], cam=[], hl=[], rings=[], tags=[], cards=[],
         kind="tutup"),
]

SCRIPT = json.load(open(os.path.join(PROJ, "tools/script.json"), encoding="utf-8"))
SCRIPT_BY_ID = {s["id"]: s for s in SCRIPT}

CSS_SCENE = """
#root{position:absolute;inset:0;font-family:Inter,sans-serif;color:#fff}
.chap{position:absolute;left:160px;top:34px;height:52px;display:flex;align-items:center;gap:16px}
.chap .n{width:52px;height:52px;border-radius:14px;background:#1D4ED8;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:28px;color:#fff}
.chap .t{font-weight:700;font-size:34px;letter-spacing:-0.01em}
.brand{position:absolute;right:160px;top:46px;font-size:22px;font-weight:700;color:#7DD3FC;letter-spacing:.04em}
.win{position:absolute;left:160px;top:104px;width:1600px;height:732px;overflow:hidden;border-radius:18px;background:#020817;box-shadow:0 0 0 2px rgba(125,211,252,.28),0 24px 60px rgba(0,0,0,.45)}
.cam{position:absolute;left:0;top:0;width:1600px;height:732px}
.cam .media{position:absolute;left:0;top:0;width:1600px;height:732px;object-fit:contain}
.hl{position:absolute;border:3px solid #7DD3FC;border-radius:12px;opacity:0;box-shadow:0 0 0 4000px rgba(2,8,23,.50),0 0 22px rgba(125,211,252,.55)}
.hl .lb{position:absolute;left:-3px;bottom:100%;margin-bottom:10px;white-space:nowrap;background:#7DD3FC;color:#0B1B3A;font-weight:700;font-size:28px;padding:6px 14px;border-radius:10px}
.hl.below .lb{bottom:auto;top:100%;margin-top:8px;margin-bottom:0}
.ring{position:absolute;width:56px;height:56px;margin:-28px 0 0 -28px;border-radius:50%;border:4px solid #fff;opacity:0;box-shadow:0 0 18px rgba(125,211,252,.9)}
.tag{position:absolute;left:184px;padding:10px 18px;border-radius:12px;font-size:28px;font-weight:700;opacity:0;max-width:1450px}
.tag.warn{top:124px;background:rgba(120,53,15,.92);border:2px solid #F59E0B;color:#FDE68A}
.tag.info{top:770px;background:rgba(11,27,58,.9);border:1px solid rgba(125,211,252,.55);color:#BAE6FD;font-size:28px;font-weight:400}
.card{position:absolute;width:380px;padding:22px 24px;border-radius:16px;background:rgba(8,20,48,.95);border:1px solid rgba(96,165,250,.6);box-shadow:0 18px 40px rgba(0,0,0,.45);opacity:0}
.card.left{left:182px;top:190px}.card.right{left:1360px;top:190px}
.card.leftlow{left:182px;top:300px}.card.center{left:420px;top:150px;width:1080px;padding:30px 40px}.card.rightlow{left:1360px;top:300px}
.card .h{font-size:28px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#7DD3FC;margin-bottom:12px}
.card .it{font-size:30px;line-height:1.28;margin:12px 0;opacity:0;padding-left:30px;position:relative}
.card .it:before{content:"";position:absolute;left:0;top:11px;width:14px;height:14px;border-radius:4px;background:#3B82F6}
.card .it small{font-size:28px;color:#BAE6FD}
"""


def esc(s):
    return html.escape(s, quote=True)


def build_scene(sc):
    sid = sc["id"]
    parts = []
    js = []
    js.append(f"const tl = gsap.timeline({{ paused: true }});")
    # chapter header
    parts.append(f'<div class="chap"><div class="n">{sc["num"]}</div><div class="t">{esc(sc["title"])}</div></div>')
    parts.append('<div class="brand">CARA GUNA DASHBOARD PSD</div>')
    if sc.get("kind") == "tutup":
        return build_tutup(sc)
    cam_items = []
    for k, m in enumerate(sc["media"]):
        mid = f"{sid}-m{k}"
        if m[0] == "v":
            _, src0, t0, d = m
            cam_items.append(
                f'<video id="{mid}" class="clip media" src="assets/psd_clean.mp4" data-start="{t0}" '
                f'data-duration="{d}" data-media-start="{src0}" data-track-index="0" muted playsinline></video>'
                f'<!-- sumber {src0:.2f}s–{src0 + d:.2f}s -->')
        else:
            _, name, t0, d = m
            cam_items.append(
                f'<img id="{mid}" class="clip media" src="assets/stills/{name}.png" data-start="{t0}" '
                f'data-duration="{d}" data-track-index="0" alt="">')
    for k, (t0, t1, rk, lab) in enumerate(sc["hl"]):
        x, y, w, h = R[rk]
        below = " below" if y < 60 else ""
        parts_lb = f'<div class="lb">{esc(lab)}</div>' if lab else ""
        cam_items.append(f'<div id="{sid}-hl{k}" class="hl{below}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{parts_lb}</div>')
        js.append(f'tl.fromTo("#{sid}-hl{k}",{{opacity:0}},{{opacity:1,duration:0.25,ease:"power2.out"}},{t0});')
        js.append(f'tl.to("#{sid}-hl{k}",{{opacity:0,duration:0.2,ease:"power2.in"}},{max(t0 + 0.3, t1 - 0.2):.2f});')
    for k, (t, x, y) in enumerate(sc["rings"]):
        cam_items.append(f'<div id="{sid}-rg{k}" class="ring" style="left:{x}px;top:{y}px"></div>')
        js.append(f'tl.fromTo("#{sid}-rg{k}",{{opacity:1,scale:0.4}},{{opacity:0,scale:1.6,duration:0.55,ease:"power2.out",immediateRender:false}},{t});')
    parts.append(f'<div class="win"><div class="cam" id="{sid}-cam" data-layout-allow-overflow>{"".join(cam_items)}</div></div>')
    js.append(f'tl.set("#{sid}-cam",{{x:0,y:0,scale:1,transformOrigin:"0 0"}},0);')
    for entry in sc["cam"]:
        t, rk, d = entry[:3]
        f = focus(R[rk] if rk else None, *(entry[3:] or []))
        js.append(f'tl.to("#{sid}-cam",{{x:{f["x"]},y:{f["y"]},scale:{f["scale"]},duration:{d},ease:"power2.inOut"}},{t});')
    for k, (t0, t1, kind, text) in enumerate(sc["tags"]):
        icon = "⚠ " if kind == "warn" else "● "
        parts.append(f'<div id="{sid}-tg{k}" class="tag {kind}">{icon}{esc(text)}</div>')
        js.append(f'tl.fromTo("#{sid}-tg{k}",{{opacity:0,y:-6}},{{opacity:1,y:0,duration:0.25,ease:"power2.out"}},{t0});')
        js.append(f'tl.to("#{sid}-tg{k}",{{opacity:0,duration:0.2}},{max(t0 + 0.3, t1 - 0.22):.2f});')
    for k, c in enumerate(sc["cards"]):
        items = "".join(f'<div id="{sid}-c{k}i{j}" class="it">{txt}</div>' for j, (_, txt) in enumerate(c["items"]))
        parts.append(f'<div id="{sid}-c{k}" class="card {c["side"]}"><div class="h">{esc(c["head"])}</div>{items}</div>')
        js.append(f'tl.fromTo("#{sid}-c{k}",{{opacity:0,x:-12}},{{opacity:1,x:0,duration:0.3,ease:"power2.out"}},{c["t0"]});')
        for j, (ti, _) in enumerate(c["items"]):
            js.append(f'tl.fromTo("#{sid}-c{k}i{j}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.3,ease:"power2.out"}},{ti});')
        js.append(f'tl.to("#{sid}-c{k}",{{opacity:0,duration:0.22}},{c["t1"] - 0.25:.2f});')
    if sc.get("kind") == "intro":
        parts.append(
            '<div id="intro-lower" class="tag info" style="top:782px;left:184px;font-size:30px;font-weight:700;color:#fff">'
            'Cara Guna Dashboard PSD</div>')
        js.append('tl.fromTo("#intro-lower",{opacity:0,y:10},{opacity:1,y:0,duration:0.35,ease:"power3.out"},0.3);')
        js.append('tl.to("#intro-lower",{opacity:0,duration:0.2},5.0);')
        parts.append(
            '<div id="intro-card" class="clip" data-start="7.8" data-duration="4.2" data-track-index="2" '
            'style="position:absolute;inset:0;background:radial-gradient(1200px 700px at 30% 30%,#13306B 0%,#0B1B3A 55%,#07122A 100%)">'
            '<div id="intro-card-in" style="position:absolute;left:0;top:300px;width:1920px;text-align:center">'
            '<img src="assets/stills/logo.png" alt="" style="width:240px;border-radius:24px">'
            '<div style="font-size:92px;font-weight:900;letter-spacing:-0.03em;margin-top:28px">Cara Guna Dashboard PSD</div>'
            '<div style="font-size:30px;color:#BAE6FD;margin-top:14px">Panduan untuk staf kaunter, terapis &amp; pengurus · Akademi &amp; Pusat Rawatan Pak Su Den</div>'
            '</div></div>')
        js.append('tl.fromTo("#intro-card-in",{opacity:0,y:24},{opacity:1,y:0,duration:0.6,ease:"power3.out"},7.85);')
    js.append(f'window.__timelines["{sid}"] = tl;')
    return wrap_scene(sid, sc["dur"], "".join(parts), "\n    ".join(js))


def build_tutup(sc):
    sid = sc["id"]
    phrases = [(0.9, "Rekod lebih tersusun"), (3.2, "Kiraan kedai dan baki mudah disemak"),
               (5.6, "Resit, slip gaji dan laporan mudah disediakan")]
    items = "".join(
        f'<div id="tutup-p{k}" style="display:flex;align-items:center;gap:26px;margin:34px 0;opacity:0">'
        f'<div style="width:56px;height:56px;border-radius:16px;background:#1D4ED8;display:flex;align-items:center;justify-content:center">'
        f'<svg width="30" height="30" viewBox="0 0 24 24"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
        f'<div style="font-size:56px;font-weight:700;letter-spacing:-0.02em">{esc(p)}</div></div>'
        for k, (_, p) in enumerate(phrases))
    parts = [
        '<div style="position:absolute;inset:0;background:radial-gradient(1300px 800px at 70% 20%,#13306B 0%,#0B1B3A 55%,#07122A 100%)"></div>',
        f'<div class="chap"><div class="n">{sc["num"]}</div><div class="t">{esc(sc["title"])}</div></div>',
        f'<div id="tutup-list" style="position:absolute;left:260px;top:250px;width:1400px">{items}</div>',
        '<div id="tutup-end" class="clip" data-start="16.8" data-duration="6.7" data-track-index="2" '
        'style="position:absolute;inset:0;background:#0B1B3A">'
        '<div id="tutup-end-in" style="position:absolute;left:0;top:270px;width:1920px;text-align:center">'
        '<img src="assets/stills/logo.png" alt="" style="width:300px;border-radius:28px">'
        '<div style="font-size:72px;font-weight:900;letter-spacing:-0.02em;margin-top:34px">Dashboard PSD · <span style="color:#7DD3FC">Bukan Sekadar Rawatan</span></div>'
        '<div style="font-size:28px;color:#BAE6FD;margin-top:16px">Akademi &amp; Pusat Rawatan Pak Su Den</div></div></div>',
    ]
    js = ["const tl = gsap.timeline({ paused: true });"]
    for k, (t, _) in enumerate(phrases):
        js.append(f'tl.fromTo("#tutup-p{k}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.5,ease:"power3.out"}},{t});')
    for k, t in enumerate((9.2, 11.6, 14.0)):
        js.append(f'tl.fromTo("#tutup-p{k}",{{scale:1}},{{scale:1.06,duration:0.35,ease:"power2.out",yoyo:true,repeat:1,transformOrigin:"0% 50%"}},{t});')
    js.append('tl.to("#tutup-list",{opacity:0,duration:0.3},16.4);')
    js.append('tl.fromTo("#tutup-end-in",{opacity:0,y:24},{opacity:1,y:0,duration:0.7,ease:"power3.out"},16.9);')
    js.append(f'window.__timelines["{sid}"] = tl;')
    return wrap_scene(sid, sc["dur"], "".join(parts), "\n    ".join(js))


def wrap_scene(sid, dur, body, js):
    return f"""<template>
  <style>{CSS_SCENE}</style>
  <div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080" data-duration="{dur}">
    {body}
  </div>
  <script>
    {js}
  </script>
</template>
"""


# ---------------------------------------------------------------------------
# Sari kata
# ---------------------------------------------------------------------------
def split_caption(text, maxc=92):
    if len(text) <= maxc:
        return [text]
    best = None
    for m in re.finditer(r"[,;] ", text):
        i = m.end()
        score = abs(i - len(text) / 2)
        if best is None or score < best[0]:
            best = (score, i)
    if best is None:
        words = text.split(" ")
        half = len(words) // 2
        return [" ".join(words[:half]), " ".join(words[half:])]
    i = best[1]
    return [text[:i].strip(), text[i:].strip()]


def build():
    t = 0.0
    hosts, audios, cues = [], [], []
    sfx_n = 0
    edl = []
    for sc in SCENES:
        sid = sc["id"]
        with open(os.path.join(PROJ, "compositions", f"{sid}.html"), "w", encoding="utf-8") as f:
            f.write(build_scene(sc))
        hosts.append(
            f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
            f'data-start="{t:.2f}" data-duration="{sc["dur"]}" data-track-index="1" data-track-kind="graphics" '
            f'data-width="1920" data-height="1080"></div>')
        for (i, st) in sc["vo"]:
            m = VO[(sid, i)]
            a0 = t + st
            audios.append(f'<audio id="vo-{sid}-{i}" src="assets/vo/{sid}_{i}.wav" data-start="{a0:.2f}" '
                          f'data-duration="{m["dur"]:.2f}" data-track-index="3" data-volume="1"></audio>')
            chunks = split_caption(m["text"])
            tot = sum(len(c) for c in chunks)
            c0 = a0
            for c in chunks:
                d = m["dur"] * len(c) / tot
                cues.append((c0, c0 + d, c))
                c0 += d
        for (rt, _, _) in sc["rings"]:
            audios.append(f'<audio id="sfx-{sfx_n}" src="assets/sfx/click.wav" data-start="{t + rt:.2f}" '
                          f'data-duration="0.09" data-track-index="4" data-volume="0.35"></audio>')
            sfx_n += 1
        edl.append(dict(id=sid, num=sc["num"], title=sc["title"], start=round(t, 2), end=round(t + sc["dur"], 2),
                        media=[dict(kind=m[0], src=(m[1] if m[0] == "v" else f"still:{m[1]}"),
                                    at=round(t + m[2], 2), dur=m[3]) for m in sc["media"]],
                        vo=[dict(line=i, at=round(t + st, 2), dur=VO[(sid, i)]["dur"], text=VO[(sid, i)]["text"])
                            for (i, st) in sc["vo"]],
                        tags=[dict(at=round(t + a, 2), end=round(t + b, 2), kind=k, text=x) for (a, b, k, x) in sc["tags"]]))
        t += sc["dur"]
    total = round(t, 2)
    # close gaps between cues slightly so subtitles do not flicker; enforce min 1.0 s
    cue_html = []
    for k, (a, b, txt) in enumerate(cues):
        nxt = cues[k + 1][0] if k + 1 < len(cues) else total
        end = min(max(b + 0.25, a + 1.0), nxt - 0.02)
        cue_html.append(f'<div id="cap-{k}" class="clip cue" data-start="{a:.2f}" data-duration="{end - a:.2f}" '
                        f'data-track-index="0"><span id="cap-{k}-t">{esc(txt)}</span></div>')
        cues[k] = (a, end, txt)
    caps_js = "\n    ".join(
        f'tl.fromTo("#cap-{k}-t",{{opacity:0}},{{opacity:1,duration:0.12}},{a:.2f});' for k, (a, b, _) in enumerate(cues))
    with open(os.path.join(PROJ, "compositions", "captions.html"), "w", encoding="utf-8") as f:
        f.write(f"""<template>
  <style>
    #root{{position:absolute;inset:0;font-family:Inter,sans-serif}}
    .cue{{position:absolute;left:0;top:856px;width:1920px;height:124px;display:flex;align-items:center;justify-content:center;text-align:center}}
    .cue span{{display:block;max-width:1540px;font-size:40px;line-height:1.32;font-weight:700;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.6)}}
  </style>
  <div id="root" data-composition-id="captions" data-width="1920" data-height="1080" data-duration="{total}">
    {"".join(cue_html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {caps_js}
    window.__timelines["captions"] = tl;
  </script>
</template>
""")
    with open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8") as f:
        f.write(f"""<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #0B1B3A; }}
      #bg {{ position: absolute; inset: 0; background: linear-gradient(180deg, #0D2148 0%, #0B1B3A 60%, #081430 100%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080" data-fps="30">
      <div id="bg"></div>
      {chr(10).join("      " + h for h in hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{total}" data-track-index="2" data-track-kind="captions" data-width="1920" data-height="1080"></div>
      {chr(10).join("      " + a for a in audios)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")

    def ts(x, sep=","):
        h = int(x // 3600); mi = int(x % 3600 // 60); s = x % 60
        return f"{h:02d}:{mi:02d}:{int(s):02d}{sep}{int(round((s - int(s)) * 1000)):03d}"

    out_dir = os.path.join(os.path.dirname(PROJ), "deliverables")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "sarikata_BM.srt"), "w", encoding="utf-8") as f:
        for k, (a, b, txt) in enumerate(cues):
            f.write(f"{k + 1}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
    json.dump(dict(total=total, scenes=edl), open(os.path.join(out_dir, "edl.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("total", total, "cues", len(cues), "sfx", sfx_n)


if __name__ == "__main__":
    build()
