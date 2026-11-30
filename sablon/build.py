"""@tarimtoprakmakina karusel üretici: HTML şablon -> 1080x1350 JPEG."""
import base64, json, sys, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
FONT_DIR = ROOT / "node_modules/@fontsource/ibm-plex-mono/files"


def b64(path):
    return base64.b64encode(pathlib.Path(path).read_bytes()).decode()


def font_faces():
    css = []
    for w in (400, 500, 600):
        for sub, rng in (("latin", "U+0000-00FF"), ("latin-ext", "U+0100-024F,U+1E00-1EFF")):
            f = FONT_DIR / f"ibm-plex-mono-{sub}-{w}-normal.woff2"
            css.append(
                f"@font-face{{font-family:'Plex Mono';font-weight:{w};"
                f"src:url(data:font/woff2;base64,{b64(f)}) format('woff2');unicode-range:{rng};}}"
            )
    return "\n".join(css)


BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
:root{--paper:#F2EEE5;--ink:#17191B;--amber:#D48A1F;--grey:#6E7174;--rule:#CFC8BA;--dark:#151719;--darkgrey:#9EA2A6}
html,body{width:1080px;height:1350px}
body{font-family:'Inter',sans-serif;color:var(--ink);background:var(--paper);-webkit-font-smoothing:antialiased;font-feature-settings:'tnum' 1,'ss01' 1}
.slide{position:relative;width:1080px;height:1350px;padding:72px 80px 0;display:flex;flex-direction:column;overflow:hidden}
.dark{background:var(--dark);color:#F2EEE5}
.top{display:flex;justify-content:space-between;align-items:center;font-family:'Plex Mono';font-size:22px;letter-spacing:.08em;text-transform:uppercase;color:var(--grey);height:40px}
.dark .top{color:var(--darkgrey)}
.kicker{display:flex;align-items:center;gap:14px}
.kicker i{display:inline-block;width:14px;height:14px;background:var(--amber)}
.foot{position:absolute;left:80px;right:80px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-family:'Plex Mono';font-size:20px;color:var(--grey);border-top:2px solid var(--rule);padding-top:20px}
.dark .foot{color:var(--darkgrey);border-top-color:#2E3135}
.sig{display:flex;align-items:center;gap:12px}
.sig img{height:26px}
h1{font-family:'Inter Display';font-weight:700;font-size:84px;line-height:1.02;letter-spacing:-.02em}
h2{font-family:'Inter Display';font-weight:700;font-size:68px;line-height:1.05;letter-spacing:-.015em;margin-top:44px}
.lead{font-size:36px;line-height:1.38;margin-top:28px;color:var(--ink)}
.dark .lead{color:#E6E1D6}
p.body{font-size:33px;line-height:1.42;margin-top:22px}
ul.pts{list-style:none;margin-top:26px}
ul.pts li{font-size:32px;line-height:1.38;padding-left:44px;position:relative;margin-top:20px}
ul.pts li:before{content:'';position:absolute;left:0;top:16px;width:22px;height:4px;background:var(--amber)}
.note{font-family:'Plex Mono';font-size:20px;line-height:1.45;color:var(--grey)}
.amber{color:var(--amber)}
.photo{position:relative;margin:36px -80px 0;height:640px;background:#2A2D30;display:flex;align-items:center;justify-content:center;color:#777;font-family:'Plex Mono';font-size:26px}
.photo img{width:100%;height:100%;object-fit:cover;display:block}
.credit{position:absolute;right:16px;bottom:12px;font-family:'Plex Mono';font-size:17px;color:#fff;background:rgba(0,0,0,.45);padding:4px 10px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:0;margin-top:40px;border-top:2px solid var(--ink)}
.cell{padding:30px 28px 30px 0;border-bottom:2px solid var(--rule)}
.cell:nth-child(odd){border-right:2px solid var(--rule)}
.cell:nth-child(even){padding-left:32px}
.num{font-family:'Inter Display';font-weight:700;font-size:64px;letter-spacing:-.02em;line-height:1}
.lbl{font-size:26px;line-height:1.35;margin-top:12px;color:#3A3D40}
.box{border:2px solid var(--ink);padding:26px 30px;margin-top:30px;background:#FBF8F2}
.box .t{font-family:'Plex Mono';font-size:20px;letter-spacing:.08em;text-transform:uppercase;color:var(--amber);margin-bottom:10px;font-weight:600}
.box p{font-size:30px;line-height:1.4}
.swipe{font-family:'Plex Mono';font-size:24px;color:var(--amber);margin-top:26px;letter-spacing:.06em}
"""


def page(inner, dark=False, idx=None, total=None, kicker="", credit_logo=True, foot_note=""):
    logo = "logo_beyaz.png" if dark else "logo_siyah.png"
    sig = (f'<span class="sig"><img src="data:image/png;base64,{b64(ROOT / "marka" / logo)}">'
           f'Özgün Tasarım Ofisi</span>') if credit_logo else ""
    counter = f"{idx:02d} / {total:02d}" if idx else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}{BASE_CSS}</style></head>
<body><div class="slide {'dark' if dark else ''}">
<div class="top"><span class="kicker"><i></i>{kicker}</span><span>{counter}</span></div>
{inner}
<div class="foot"><span>@tarimtoprakmakina{(' · ' + foot_note) if foot_note else ''}</span>{sig}</div>
</div></body></html>"""


def photo(src, credit):
    """Basın fotoğrafını kırpmadan, kendi oranında tam genişlikte yerleştirir."""
    style = ""
    if src and pathlib.Path(src).exists():
        from PIL import Image
        w, h = Image.open(src).size
        style = f' style="height:{round(1080 * h / w)}px"'
        img = f'<img src="data:image/jpeg;base64,{b64(src)}">'
    else:
        img = "FOTOĞRAF (CLAAS basın görseli)"
    return f'<div class="photo"{style}>{img}<span class="credit">{credit}</span></div>'


FONTS = font_faces()


def render(slides, outdir):
    outdir = pathlib.Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for i, html in enumerate(slides, 1):
            (outdir / f"{i:02d}.html").write_text(html, encoding="utf-8")
            pg.set_content(html, wait_until="load")
            pg.wait_for_timeout(150)
            pg.screenshot(path=str(outdir / f"{i:02d}.jpg"), type="jpeg", quality=92,
                          clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
        b.close()
