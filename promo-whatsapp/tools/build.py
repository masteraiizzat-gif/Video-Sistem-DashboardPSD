#!/usr/bin/env python3
"""Promo WhatsApp (9:16, 30 s) — "Hujung hari di kaunter" → Dashboard PSD.

Semua klip UI daripada salinan kerja assets/psd_clean.mp4 (= rakaman asal, bar pelayar dibuang,
data sensitif dikaburkan; timecode sama dengan rakaman asal). Koordinat rect = piksel 1600x732.
Jalankan: python3 tools/build.py
"""
import os

PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SW, SH = 1000, 860          # tetingkap shot UI
SX, SY = 40, 560


def fit(rect, smax=2.6):
    x, y, w, h = rect
    s = min(SW / w, SH / h, smax)
    tx = SW / 2 - (x + w / 2) * s
    ty = SH / 2 - (y + h / 2) * s
    if 1600 * s >= SW:
        tx = min(0, max(SW - 1600 * s, tx))
    if 732 * s >= SH:
        ty = min(0, max(SH - 732 * s, ty))
    return dict(x=round(tx, 1), y=round(ty, 1), scale=round(s, 3))


RECT = {
    "btn": (1290, 0, 200, 90), "modal": (370, 0, 860, 732), "footer": (380, 636, 340, 66),
    "pecahan": (396, 395, 794, 215), "resit": (900, 500, 550, 110), "slip": (1000, 395, 450, 205),
    "eksport": (940, 410, 500, 64),
}

BASE_CSS = """
#root{position:absolute;inset:0;font-family:Inter,sans-serif;color:#fff;overflow:hidden}
.ttl{position:absolute;left:60px;width:960px;text-align:center;font-weight:900;font-size:96px;line-height:1.05;letter-spacing:-0.03em;opacity:0}
.sub{position:absolute;left:60px;width:960px;text-align:center;font-size:46px;font-weight:700;color:#BAE6FD;opacity:0}
.step{position:absolute;left:0;width:1080px;text-align:center;top:300px;font-size:34px;font-weight:700;letter-spacing:.14em;color:#7DD3FC;opacity:0}
.shot{position:absolute;left:40px;top:560px;width:1000px;height:860px;overflow:hidden;border-radius:30px;background:#020817;box-shadow:0 0 0 3px rgba(125,211,252,.35),0 30px 80px rgba(0,0,0,.5)}
.cam{position:absolute;left:0;top:0;width:1600px;height:732px}
.cam .media{position:absolute;left:0;top:0;width:1600px;height:732px}
.ring{position:absolute;width:90px;height:90px;margin:-45px 0 0 -45px;border-radius:50%;border:6px solid #fff;opacity:0;box-shadow:0 0 24px rgba(125,211,252,.9)}
.note{position:absolute;left:60px;width:960px;top:1470px;text-align:center;font-size:40px;color:#E0F2FE;opacity:0}
"""


def scene(sid, dur, body, js, css="", variables=None):
    var_attr = ""
    if variables:
        import json
        var_attr = " data-composition-variables='" + json.dumps(variables, ensure_ascii=False) + "'"
    return f"""<template>
  <style>{BASE_CSS}{css}</style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920" data-duration="{dur}"{var_attr}>
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
"""


def ttl(id_, text, top, size=96, extra=""):
    return f'    <div id="{id_}" class="ttl" style="top:{top}px;font-size:{size}px;{extra}">{text}</div>\n'


def show(id_, t, d=0.0, kind="stamp", out=None):
    """kind: now (visible at t), stamp (scale punch), rise, fade."""
    if kind == "now":
        s = f'    tl.set("#{id_}",{{opacity:1}},{t});\n'
    elif kind == "stamp":
        s = f'    tl.fromTo("#{id_}",{{opacity:0,scale:1.28}},{{opacity:1,scale:1,duration:0.22,ease:"power4.out",immediateRender:false}},{t});\n'
    elif kind == "rise":
        s = f'    tl.fromTo("#{id_}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.35,ease:"power3.out",immediateRender:false}},{t});\n'
    else:
        s = f'    tl.fromTo("#{id_}",{{opacity:0}},{{opacity:1,duration:0.3,immediateRender:false}},{t});\n'
    if out is not None:
        s += f'    tl.set("#{id_}",{{opacity:0}},{out});\n'
    return s


def cam_to(sid, t, rect, d=0.0, smax=2.6):
    f = fit(RECT[rect], smax)
    if d <= 0:
        return f'    tl.set("#{sid}-cam",{{x:{f["x"]},y:{f["y"]},scale:{f["scale"]},transformOrigin:"0 0"}},{t});\n'
    return f'    tl.to("#{sid}-cam",{{x:{f["x"]},y:{f["y"]},scale:{f["scale"]},duration:{d},ease:"power3.inOut"}},{t});\n'


def ring(sid, k, x, y, t):
    html = f'<div id="{sid}-rg{k}" class="ring" style="left:{x}px;top:{y}px"></div>'
    js = f'    tl.fromTo("#{sid}-rg{k}",{{opacity:1,scale:0.35}},{{opacity:0,scale:1.7,duration:0.5,ease:"power2.out",immediateRender:false}},{t});\n'
    return html, js


def video(id_, src, t, d):
    return (f'<video id="{id_}" class="clip media" src="assets/psd_clean.mp4" data-start="{t}" data-duration="{d}" '
            f'data-media-start="{src}" data-track-index="0" muted playsinline></video>')


def still(id_, name, t, d):
    return f'<img id="{id_}" class="clip media" src="assets/stills/{name}.png" data-start="{t}" data-duration="{d}" data-track-index="0" alt="">'


RECEIPTS = [("A06", "Urutan Seluruh Badan (1j30m)", "150.00"), ("A04", "Urutan Separuh Badan", "75.00"),
            ("A02", "Urutan Tangan / Kaki", "40.00"), ("A01", "Urutan Sengkak Perut", "30.00")]


def receipt_html(id_, code, name, price, style):
    return (f'<div id="{id_}" class="rcpt" style="{style}"><div class="rh">RESIT · KAUNTER</div>'
            f'<div class="rl"><span>{code} {name}</span></div><div class="rp">RM {price}</div>'
            f'<div class="rz">- - - - - - - - - - - - - -</div></div>')


# ------------------------------------------------------------------ S1 malam (0–6)
def s_malam():
    css = """
#bg1{position:absolute;inset:0;background:radial-gradient(900px 700px at 50% 30%,#5A3A1A 0%,#2A1A0E 55%,#140C06 100%)}
.clk{position:absolute;left:0;width:1080px;top:250px;text-align:center;font-family:'Space Mono',monospace;font-weight:700;font-size:132px;color:#FBBF24;opacity:0;text-shadow:0 0 40px rgba(251,191,36,.45)}
.rcpt{position:absolute;width:560px;padding:26px 30px;background:#F3EEE2;color:#2B2218;font-family:'Space Mono',monospace;border-radius:6px;box-shadow:0 18px 40px rgba(0,0,0,.55);opacity:0}
.rcpt .rh{font-size:28px;font-weight:700;letter-spacing:.08em;margin-bottom:10px}
.rcpt .rl{font-size:30px;line-height:1.25}
.rcpt .rp{font-size:44px;font-weight:700;margin-top:8px}
.rcpt .rz{font-size:22px;color:#766B5B;margin-top:6px}
.calc{position:absolute;left:640px;top:1360px;width:380px;height:300px;border-radius:26px;background:#1F2937;box-shadow:0 18px 40px rgba(0,0,0,.6)}
.calc .scr{position:absolute;left:24px;top:24px;width:332px;height:110px;border-radius:12px;background:#A7B59A}
.cd{position:absolute;right:20px;top:18px;font-family:'Space Mono',monospace;font-weight:700;font-size:64px;color:#1f2a1a;opacity:0}
.calc .keys{position:absolute;left:24px;top:152px;width:332px;height:124px;background:repeating-linear-gradient(90deg,#374151 0 70px,transparent 70px 84px);border-radius:10px;opacity:.9}
.mark{position:absolute;font-weight:900;font-style:italic;color:#EF4444;font-size:58px;opacity:0;transform:rotate(-8deg)}
"""
    b = '    <div id="bg1"></div>\n'
    clocks = ["21:30", "21:52", "22:18", "22:41", "23:06"]
    for k, c in enumerate(clocks):
        b += f'    <div id="m-clk{k}" class="clk">{c}</div>\n'
    b += ttl("m-t0", "Pukul 9:30 malam.", 470, 92)
    b += f'    <div id="m-t0b" class="sub" style="top:580px;font-size:58px;color:#FDE68A">Kaunter belum tutup.</div>\n'
    b += ttl("m-t1", "Kedai dapat berapa?", 500, 92)
    b += ttl("m-t2", "Terapis dapat berapa?", 500, 92)
    b += ttl("m-t3", "Kira semula… lagi.", 500, 92, "color:#FCA5A5")
    b += '    <div id="m-pile" style="position:absolute;inset:0" data-layout-allow-overlap>\n'
    poses = [("left:60px;top:830px", -3), ("left:90px;top:1090px", 2), ("left:50px;top:1300px", -2), ("left:100px;top:1500px", 3)]
    for k, ((code, name, price), (pos, rot)) in enumerate(zip(RECEIPTS, poses)):
        b += "      " + receipt_html(f"m-r{k}", code, name, price, pos) + "\n"
    b += ('      <div class="calc"><div class="scr">' +
          "".join(f'<div id="m-cd{k}" class="cd"{" style=" + chr(34) + "color:#B91C1C" + chr(34) if k == 4 else ""}>{v}</div>'
                  for k, v in enumerate(["150", "150−50", "100", "75−?", "ERR"])) +
          '</div><div class="keys"></div></div>\n')
    b += '      <div id="m-mk0" class="mark" style="left:640px;top:1000px">kedai = ?</div>\n'
    b += '      <div id="m-mk1" class="mark" style="left:660px;top:1170px">terapis = ?</div>\n'
    b += '    </div>\n'
    js = ""
    js += show("m-clk0", 0, kind="now", out=2.0)
    for k, t in enumerate([2.0, 3.0, 4.0, 5.0], start=1):
        js += show(f"m-clk{k}", t, kind="now", out=(t + 1.0 if k < 4 else None))
    js += show("m-t0", 0, kind="now", out=2.0) + show("m-t0b", 0.7, kind="fade", out=2.0)
    js += show("m-t1", 2.0, out=3.4) + show("m-t2", 3.4, out=4.8) + show("m-t3", 4.8)
    js += show("m-r0", 0, kind="now")
    for k, t in enumerate([2.0, 2.6, 3.2], start=1):
        rot = poses[k][1]
        js += (f'    tl.fromTo("#m-r{k}",{{opacity:1,y:-900,rotation:{rot * 3}}},{{opacity:1,y:0,rotation:{rot},'
               f'duration:0.32,ease:"power3.in",immediateRender:false}},{t - 0.32});\n')
    js += f'    tl.set("#m-r0",{{rotation:{poses[0][1]}}},0);\n'
    cds = [0, 1.0, 2.4, 3.3, 4.6]
    for k, t in enumerate(cds):
        js += show(f"m-cd{k}", t, kind="now", out=(cds[k + 1] if k + 1 < len(cds) else None))
    js += show("m-mk0", 3.8) + show("m-mk1", 4.3)
    for i, dx in enumerate([14, -12, 10, -8, 6, 0]):
        js += f'    tl.to("#m-pile",{{x:{dx},duration:0.06}},{5.2 + i * 0.06:.2f});\n'
    js += '    tl.to("#root",{opacity:0.0,duration:0.12},5.88);\n'
    return scene("malam", 6.0, b, js, css)


# ------------------------------------------------------------------ S2 reveal (6–8)
def s_reveal():
    css = """
#bg2{position:absolute;inset:0;background:radial-gradient(1000px 900px at 50% 40%,#16357A 0%,#0B1B3A 60%,#07122A 100%)}
.rcpt{position:absolute;left:260px;top:820px;width:560px;height:260px;padding:26px 30px;background:#F3EEE2;color:#2B2218;font-family:'Space Mono',monospace;border-radius:6px;opacity:0}
#r-btn{position:absolute;left:250px;top:860px;width:580px;height:160px;border-radius:44px;background:linear-gradient(180deg,#3B82F6,#1D4ED8);display:flex;align-items:center;justify-content:center;gap:22px;font-size:68px;font-weight:700;box-shadow:0 20px 60px rgba(59,130,246,.55);opacity:0}
#r-word{position:absolute;left:0;width:1080px;top:1120px;text-align:center;font-size:84px;font-weight:900;letter-spacing:-0.02em;clip-path:inset(0 100% 0 0)}
#r-cur{position:absolute;left:700px;top:1040px;width:84px;opacity:0}
"""
    b = '    <div id="bg2"></div>\n'
    b += ttl("r-t", 'Biar <span style="color:#7DD3FC">sistem</span> yang kira.', 500, 100)
    b += '    <div id="r-rc" class="rcpt"><div style="font-size:28px;font-weight:700">RESIT · KAUNTER</div><div style="font-size:30px;margin-top:10px">A06 Urutan Seluruh Badan</div><div style="font-size:44px;font-weight:700;margin-top:8px">RM 150.00</div></div>\n'
    b += '    <div id="r-btn"><span style="font-size:84px;font-weight:400">+</span>Rekod Baru</div>\n'
    b += '    <div id="r-word">Dashboard PSD</div>\n'
    b += ('    <svg id="r-cur" viewBox="0 0 24 24"><path d="M4 2l15 11-6.5 1.2L16 21l-3 1.4-3.6-6.9L4 20z" fill="#fff" stroke="#0B1B3A" stroke-width="1.2"/></svg>\n')
    js = '    tl.fromTo("#root",{opacity:0},{opacity:1,duration:0.12},0);\n'
    js += '    tl.fromTo("#r-rc",{opacity:1,y:-700,rotation:-10},{opacity:1,y:0,rotation:0,duration:0.3,ease:"power3.out",immediateRender:false},0.0);\n'
    js += '    tl.to("#r-rc",{scaleY:0.6,opacity:0,duration:0.25,ease:"power2.in"},0.38);\n'
    js += '    tl.fromTo("#r-btn",{opacity:0,scale:0.7},{opacity:1,scale:1,duration:0.35,ease:"back.out(2)",immediateRender:false},0.45);\n'
    js += show("r-t", 0.15, kind="stamp")
    js += '    tl.to("#r-word",{clipPath:"inset(0 0% 0 0)",duration:0.45,ease:"power3.out"},1.0);\n'
    js += '    tl.fromTo("#r-cur",{opacity:0,x:200,y:240},{opacity:1,x:0,y:0,duration:0.35,ease:"power3.out",immediateRender:false},1.2);\n'
    js += '    tl.to("#r-btn",{scale:0.93,duration:0.08},1.6);\n    tl.to("#r-btn",{scale:1,duration:0.04},1.68);\n'
    js += '    tl.to("#r-btn",{scale:4,opacity:0,duration:0.3,ease:"power3.in"},1.72);\n'
    js += '    tl.to(["#r-t","#r-word","#r-cur"],{opacity:0,duration:0.2},1.75);\n'
    return scene("reveal", 2.0, b, js, css)


def shot_scene(sid, dur, media, cams, rings_, extra_html, extra_js, css=""):
    cam_html = "".join(media)
    rjs = ""
    for k, (x, y, t) in enumerate(rings_):
        h, j = ring(sid, k, x, y, t)
        cam_html += h
        rjs += j
    b = '    <div class="bgn" style="position:absolute;inset:0;background:radial-gradient(1000px 900px at 50% 30%,#16357A 0%,#0B1B3A 60%,#07122A 100%)"></div>\n'
    b += extra_html.get("under", "")
    b += f'    <div id="{sid}-shot" class="shot"><div class="cam" id="{sid}-cam" data-layout-allow-overflow>{cam_html}</div></div>\n'
    b += extra_html.get("over", "")
    js = "".join(cam_to(sid, *c) for c in cams) + rjs + extra_js
    return scene(sid, dur, b, js, css)


# ------------------------------------------------------------------ S3 rekod (8–12.6)
def s_rekod():
    over = ('    <div id="k-s1" class="step">LANGKAH 1</div>\n' + ttl("k-t1", "Tekan Rekod Baru", 360) +
            '    <div id="k-s2" class="step">LANGKAH 2</div>\n' + ttl("k-t2", "Pilih rawatan", 360) +
            '    <div id="k-n1" class="note">Di kaunter atau di telefon</div>\n'
            '    <div id="k-n2" class="note">63 perkhidmatan terus dari katalog</div>\n')
    js = (show("k-s1", 0, kind="now", out=2.0) + show("k-t1", 0, kind="now", out=2.0) + show("k-n1", 0.25, kind="fade", out=2.0) +
          show("k-s2", 2.0, kind="now") + show("k-t2", 2.0) + show("k-n2", 2.4, kind="fade"))
    js += '    tl.fromTo("#rekod-shot",{scale:1.25,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power3.out",immediateRender:false},0);\n'
    return shot_scene("rekod", 4.6,
                      [video("rekod-v0", 69.6, 0.0, 2.0), video("rekod-v1", 107.55, 2.0, 2.6)],
                      [(0.0, "btn"), (0.75, "modal", 0.5), (2.0, "modal")],
                      [(1389, 42, 0.5), (746, 446, 4.0)], {"over": over}, js)


# ------------------------------------------------------------------ S4 kira (12.6–20)
def s_kira():
    css = """
.big{position:absolute;left:0;width:1080px;text-align:center;font-weight:900;letter-spacing:-0.03em;opacity:0}
.lbl{font-size:40px;font-weight:700;letter-spacing:.14em;color:#93C5FD;display:block;margin-bottom:6px}
#q-split{position:absolute;left:538px;top:1010px;width:4px;height:0;background:#7DD3FC}
"""
    over = ttl("q-t1", "Kedai &amp; baki<br>dikira sendiri", 300, 96)
    over += '    <div id="q-n150" class="big" style="top:760px;font-size:200px"><span class="lbl">JUMLAH</span>RM150</div>\n'
    over += '    <div id="q-split"></div>\n'
    over += '    <div id="q-nk" class="big" style="top:1060px;left:-270px;font-size:150px;color:#4ADE80"><span class="lbl" style="color:#86EFAC">KEDAI</span>RM50</div>\n'
    over += '    <div id="q-nb" class="big" style="top:1060px;left:270px;font-size:150px"><span class="lbl">BAKI</span>RM100</div>\n'
    over += '    <div id="q-tier" class="note" style="top:1420px">Tier RM150 → kedai RM50</div>\n'
    over += ttl("q-t2", "Ikut jadual tier,<br>tanpa kalkulator", 300, 92)
    over += '    <div id="q-n2" class="note">Pecahan gaji terapis pun siap</div>\n'
    js = show("q-t1", 0.1, kind="stamp", out=4.4)
    js += '    tl.to("#kira-shot",{opacity:0,scale:0.92,duration:0.3,ease:"power2.in"},1.35);\n'
    js += show("q-n150", 1.45, kind="stamp")
    js += '    tl.to("#q-n150",{y:-120,scale:0.8,duration:0.35,ease:"power3.inOut"},2.4);\n'
    js += '    tl.to("#q-split",{height:380,duration:0.3,ease:"power2.out"},2.6);\n'
    js += show("q-nk", 2.4, kind="stamp") + show("q-nb", 3.4, kind="stamp") + show("q-tier", 2.7, kind="rise")
    js += '    tl.to(["#q-n150","#q-nk","#q-nb","#q-split","#q-tier"],{opacity:0,duration:0.25},4.3);\n'
    js += '    tl.fromTo("#kira-shot",{opacity:0,scale:0.92},{opacity:1,scale:1,duration:0.35,ease:"power3.out",immediateRender:false},4.4);\n'
    js += show("q-t2", 4.5, kind="stamp") + show("q-n2", 5.4, kind="rise")
    return shot_scene("kira", 7.4,
                      [still("kira-i0", "kira_form", 0.0, 4.4), still("kira-i1", "semak_hold", 4.4, 3.0)],
                      [(0.0, "modal"), (0.35, "footer", 0.5, 2.8), (4.4, "pecahan", 0, 1.3)],
                      [], {"over": over}, js, css)


# ------------------------------------------------------------------ S5 trio (20–23)
def s_trio():
    items = [("Resit", "PDF · WhatsApp"), ("Slip gaji", "Elaun · potongan · cetak"), ("Laporan", "Excel · Google Sheet · PDF")]
    over = ""
    js = ""
    for k, (w, s) in enumerate(items):
        over += ttl(f"t-w{k}", w, 330, 140)
        over += f'    <div id="t-s{k}" class="note">{s}</div>\n'
        js += show(f"t-w{k}", k, kind="stamp", out=(k + 1 if k < 2 else None)) + show(f"t-s{k}", k + 0.15, kind="fade", out=(k + 1 if k < 2 else None))
        js += f'    tl.fromTo("#trio-shot",{{scale:1.08}},{{scale:1,duration:0.25,ease:"power3.out",immediateRender:false}},{k});\n'
    js += '    tl.to("#root",{opacity:0,duration:0.15},2.85);\n'
    return shot_scene("trio", 3.0,
                      [video("trio-v0", 225.0, 0.0, 1.0), still("trio-i1", "gaji_slip", 1.0, 1.0), video("trio-v2", 230.0, 2.0, 1.0)],
                      [(0.0, "resit", 0, 1.9), (1.0, "slip", 0, 2.2), (2.0, "eksport", 0, 2.0)],
                      [(1326, 553, 0.35)], {"over": over}, js)


# ------------------------------------------------------------------ S6 tutup (23–30)
def s_tutup():
    variables = [
        {"id": "cta", "type": "string", "label": "Butang CTA", "default": "WhatsApp untuk demo"},
        {"id": "phone", "type": "string", "label": "No. WhatsApp", "default": "[No. WhatsApp anda]"},
        {"id": "proof", "type": "string", "label": "Baris bukti",
         "default": "Kini digunakan di Akademi & Pusat Rawatan Pak Su Den"},
    ]
    css = """
#bg6{position:absolute;inset:0;background:radial-gradient(1000px 900px at 50% 35%,#16357A 0%,#0B1B3A 60%,#07122A 100%)}
#e-clk{position:absolute;left:0;width:1080px;top:330px;text-align:center;font-family:'Space Mono',monospace;font-weight:700;font-size:150px;color:#4ADE80;opacity:0}
#e-mark{position:absolute;left:250px;top:560px;width:580px;height:160px;border-radius:44px;background:linear-gradient(180deg,#3B82F6,#1D4ED8);display:flex;align-items:center;justify-content:center;gap:22px;font-size:68px;font-weight:700;box-shadow:0 20px 60px rgba(59,130,246,.55);opacity:0}
#e-word{position:absolute;left:0;width:1080px;top:770px;text-align:center;font-size:120px;font-weight:900;letter-spacing:-0.03em;clip-path:inset(0 100% 0 0)}
#e-tag{position:absolute;left:60px;width:960px;top:930px;text-align:center;font-size:48px;line-height:1.25;color:#BAE6FD;opacity:0}
#e-cta{position:absolute;left:160px;top:1150px;width:760px;height:150px;border-radius:75px;background:#25D366;color:#06301A;display:flex;align-items:center;justify-content:center;font-size:58px;font-weight:900;opacity:0;box-shadow:0 18px 50px rgba(37,211,102,.4)}
#e-phone{position:absolute;left:60px;width:960px;top:1330px;text-align:center;font-size:56px;font-weight:700;opacity:0}
#e-proof{position:absolute;left:90px;width:900px;top:1480px;text-align:center;font-size:34px;color:#93C5FD;opacity:0}
"""
    b = '    <div id="bg6"></div>\n'
    b += '    <div id="e-clk">21:30 ✓</div>\n'
    b += ttl("e-claim", "Kaunter tutup<br>tepat masa.", 560, 120)
    b += '    <div id="e-mark"><span style="font-size:84px;font-weight:400">+</span>Rekod Baru</div>\n'
    b += '    <div id="e-word">Dashboard PSD</div>\n'
    b += '    <div id="e-tag">Sistem rekod, resit &amp; gaji<br>untuk pusat rawatan</div>\n'
    b += '    <div id="e-cta" data-var-text="cta">WhatsApp untuk demo</div>\n'
    b += '    <div id="e-phone" data-var-text="phone">[No. WhatsApp anda]</div>\n'
    b += '    <div id="e-proof" data-var-text="proof">Kini digunakan di Akademi &amp; Pusat Rawatan Pak Su Den</div>\n'
    js = '    tl.fromTo("#root",{opacity:0},{opacity:1,duration:0.15},0);\n'
    js += show("e-clk", 0.05, kind="stamp", out=2.5) + show("e-claim", 0.5, kind="stamp", out=2.5)
    js += '    tl.fromTo("#e-mark",{opacity:1,y:-900,rotation:-8},{opacity:1,y:0,rotation:0,duration:0.38,ease:"power3.in",immediateRender:false},2.12);\n'
    js += '    tl.to("#e-mark",{scaleY:0.88,scaleX:1.06,duration:0.07},2.5);\n    tl.to("#e-mark",{scaleY:1,scaleX:1,duration:0.18,ease:"back.out(3)"},2.57);\n'
    js += '    tl.to("#e-word",{clipPath:"inset(0 0% 0 0)",duration:0.5,ease:"power3.out"},2.85);\n'
    js += show("e-tag", 3.35, kind="rise") + show("e-cta", 3.9, kind="stamp") + show("e-phone", 4.2, kind="rise") + show("e-proof", 4.45, kind="fade")
    js += '    tl.to("#e-cta",{scale:1.05,duration:0.18,yoyo:true,repeat:1},5.5);\n'
    return scene("tutup", 7.0, b, js, css, variables)


SCENES = [("malam", 0.0, 6.0, s_malam), ("reveal", 6.0, 2.0, s_reveal), ("rekod", 8.0, 4.6, s_rekod),
          ("kira", 12.6, 7.4, s_kira), ("trio", 20.0, 3.0, s_trio), ("tutup", 23.0, 7.0, s_tutup)]
SFX = [("pop", 1.68), ("pop", 2.28), ("pop", 2.88), ("whoosh", 5.6), ("click", 7.6), ("click", 8.5), ("whoosh", 8.7),
       ("click", 12.0), ("whoosh", 12.95), ("ding", 14.05), ("pop", 15.0), ("pop", 16.0), ("whoosh", 16.95),
       ("whoosh", 19.9), ("click", 20.35), ("whoosh", 20.9), ("whoosh", 21.9), ("whoosh", 22.85), ("pop", 25.5),
       ("ding", 26.9)]
SFX_LEN = {"pop": 0.12, "whoosh": 0.45, "click": 0.09, "ding": 0.9}


def build():
    hosts = ""
    for sid, st, d, fn in SCENES:
        with open(os.path.join(PROJ, "compositions", f"{sid}.html"), "w", encoding="utf-8") as f:
            f.write(fn())
        hosts += (f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
                  f'data-start="{st}" data-duration="{d}" data-track-index="1" data-track-kind="graphics" '
                  f'data-width="1080" data-height="1920"></div>\n')
    aud = '      <audio id="music" src="assets/audio/music.wav" data-start="0" data-duration="30" data-track-index="3" data-volume="1.6"></audio>\n'
    used = {}
    for k, (name, t) in enumerate(SFX):
        lane = 4 if all(abs(t - u) > SFX_LEN[name] for u in used.get(4, [])) else 5
        used.setdefault(lane, []).append(t)
        aud += (f'      <audio id="sfx-{k}" src="assets/audio/{name}.wav" data-start="{t}" data-duration="{SFX_LEN[name]}" '
                f'data-track-index="{lane}" data-volume="0.8"></audio>\n')
    with open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8") as f:
        f.write(f"""<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #0B1B3A; }}
      #bg {{ position: absolute; inset: 0; background: #0B1B3A; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="30" data-width="1080" data-height="1920" data-fps="30">
      <div id="bg"></div>
{hosts}{aud}    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
    print("ok")


if __name__ == "__main__":
    build()
