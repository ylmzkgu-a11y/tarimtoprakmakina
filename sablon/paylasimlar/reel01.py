"""Reels 1: Claas CUBIX, 1080x1920, 30 fps. Her sahne ayrı HTML; render(t) ile kare kare çizilir."""
import sys, os, subprocess, pathlib
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from build import FONTS, b64
from playwright.sync_api import sync_playwright

W, H, FPS = 1080, 1920, 30
OUT = pathlib.Path("/home/claude/work/out/reel01")
OUT.mkdir(parents=True, exist_ok=True)
P_COVER = "/home/claude/work/foto/1057469.jpg"
P_MEDAL = "/home/claude/work/foto/1057468.jpg"
LOGO_W = b64("/home/claude/work/marka/logo_beyaz.png")

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;background:#151719;overflow:hidden}
body{font-family:'Inter',sans-serif;color:#F2EEE5;-webkit-font-smoothing:antialiased}
.abs{position:absolute}
.kick{left:80px;top:250px;font-family:'Plex Mono';font-size:30px;letter-spacing:.1em;color:#9EA2A6;text-transform:uppercase;display:flex;align-items:center;gap:16px}
.kick i{display:inline-block;width:18px;height:18px;background:#D48A1F}
.h{font-family:'Inter Display';font-weight:800;letter-spacing:-.02em;line-height:1.02}
.amber{color:#D48A1F}
.sub{font-size:46px;line-height:1.3;color:#E6E1D6}
.mono{font-family:'Plex Mono'}
.foot{left:80px;right:120px;top:1450px;display:flex;justify-content:space-between;align-items:center;font-family:'Plex Mono';font-size:28px;color:#9EA2A6}
.foot img{height:34px}
.credit{font-family:'Plex Mono';font-size:22px;color:#fff;background:rgba(0,0,0,.5);padding:4px 10px}
"""

JS_LIB = """
var cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
var p=(t,s,d)=>cl((t-s)/d);
var eo=x=>1-Math.pow(1-x,3);
var eb=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
function inUp(id,t,s,d=0.35,dy=60){const e=document.getElementById(id);const k=eo(p(t,s,d));e.style.opacity=k;e.style.transform=`translateY(${(1-k)*dy}px)`;}
function pop(id,t,s,d=0.4){const e=document.getElementById(id);const x=p(t,s,d);e.style.opacity=cl(x*3);e.style.transform=`scale(${0.6+0.4*eb(x)})`;}
function fade(id,t,s,d=0.3){document.getElementById(id).style.opacity=eo(p(t,s,d));}
"""

FOOT = f'<div class="abs foot"><span>@tarimtoprakmakina</span><img src="data:image/png;base64,{LOGO_W}"></div>'
KICK = '<div class="abs kick"><i></i>{}</div>'


def doc(body, js):
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body>{body}<script>{JS_LIB}function render(t){{{js}}}</script></body></html>")


def photo_tag(src, top, id_):
    from PIL import Image
    w, h = Image.open(src).size
    hh = round(W * h / w)
    return (f'<div id="{id_}" class="abs" style="left:0;top:{top}px;width:1080px;height:{hh}px">'
            f'<img src="data:image/jpeg;base64,{b64(src)}" style="width:100%;height:100%;display:block">'
            f'<span class="abs credit" style="right:14px;bottom:12px">Görsel: CLAAS</span></div>'), hh


scenes = []

# S1 Kanca (3.5 sn)
ph, hh = photo_tag(P_COVER, 330, "ph")
scenes.append(("s1", 3.5, doc(
    KICK.format("Agritechnica 2025 · Altın madalya") + ph +
    f'<div id="t1" class="abs h" style="left:80px;top:{330+hh+56}px;font-size:116px">Saatte<br><span class="amber">70 ton</span> saman!</div>'
    f'<div id="t2" class="abs sub" style="left:80px;top:{330+hh+320}px;width:900px">Claas CUBIX, altın madalyayı seri üretimden önce aldı.</div>'
    + FOOT,
    "inUp('ph',t,0,0.35,80); pop('t1',t,0.25,0.45); inUp('t2',t,1.4,0.4);")))

# S2 Rakam (4 sn)
scenes.append(("s2", 4.0, doc(
    KICK.format("Claas CUBIX") +
    '<div id="n" class="abs h amber" style="left:80px;top:470px;font-size:300px">0</div>'
    '<div id="u" class="abs h" style="left:86px;top:790px;font-size:84px">ton / saat</div>'
    '<div id="l1" class="abs sub" style="left:80px;top:960px;width:900px;font-size:54px"><b>Dakikada 1 tondan fazla saman.</b></div>'
    '<div id="l2" class="abs sub" style="left:80px;top:1110px;width:900px">550 kiloluk balyadan dakikada 2\'den fazla.</div>'
    + FOOT,
    "const k=eo(p(t,0.05,1.3));document.getElementById('n').textContent=Math.round(70*k);"
    "fade('n',t,0,0.15);inUp('u',t,0.3);inUp('l1',t,1.5);inUp('l2',t,2.4);")))

# S3 Volanlar (5 sn)
def wheel(cx, cy, id_):
    spokes = "".join(
        f'<line x1="0" y1="0" x2="{150*__import__("math").cos(a*3.14159/3):.1f}" y2="{150*__import__("math").sin(a*3.14159/3):.1f}" stroke="#F2EEE5" stroke-width="10"/>'
        for a in range(6))
    return (f'<g transform="translate({cx},{cy})"><circle r="170" fill="none" stroke="#D48A1F" stroke-width="22"/>'
            f'<g id="{id_}">{spokes}<circle r="26" fill="#F2EEE5"/></g></g>')

scenes.append(("s3", 5.0, doc(
    KICK.format("Gücün sırrı") +
    '<div id="t" class="abs h" style="left:80px;top:330px;font-size:104px">İki volan</div>'
    f'<svg id="sv" class="abs" style="left:0;top:560px" width="1080" height="440" viewBox="0 0 1080 440">'
    f'{wheel(300,220,"w1")}{wheel(780,220,"w2")}</svg>'
    '<div id="k1" class="abs mono" style="left:215px;top:1030px;font-size:40px;color:#F2EEE5">202 kg</div>'
    '<div id="k2" class="abs mono" style="left:695px;top:1030px;font-size:40px;color:#F2EEE5">202 kg</div>'
    '<div id="rpm" class="abs h amber" style="left:80px;top:1110px;font-size:76px">0 devir/dk</div>'
    '<div id="l" class="abs sub" style="left:80px;top:1230px;width:880px;font-size:42px">Dönerken enerji biriktirir, piston samanı sıkıştırırken verir.</div>'
    + FOOT,
    "pop('t',t,0,0.35);fade('sv',t,0.15,0.3);fade('k1',t,0.5);fade('k2',t,0.7);"
    "const sp=eo(p(t,0.2,1.6));const a1=360*1.4*Math.max(0,t-0.2)*sp;"
    "document.getElementById('w1').setAttribute('transform',`rotate(${a1})`);"
    "document.getElementById('w2').setAttribute('transform',`rotate(${a1*0.97+20})`);"
    "fade('rpm',t,0.3);document.getElementById('rpm').textContent=(Math.round(1650*eo(p(t,0.3,1.6)))).toLocaleString('tr-TR')+' devir/dk';"
    "inUp('l',t,2.2);")))

# S4 Sigorta cıvatası (4.5 sn)
scenes.append(("s4", 4.5, doc(
    KICK.format("Aşırı yük koruması") +
    '<div id="t" class="abs h" style="left:80px;top:330px;font-size:100px">Sigorta<br>cıvatası</div>'
    '<svg id="b" class="abs" style="left:640px;top:300px" width="300" height="300" viewBox="0 0 240 240" fill="none" stroke="#F2EEE5" stroke-width="7">'
    '<polygon points="70,40 170,40 190,75 170,110 70,110 50,75"/><rect x="96" y="110" width="48" height="110"/>'
    '<line x1="96" y1="128" x2="144" y2="140"/><line x1="96" y1="160" x2="144" y2="172"/><line x1="96" y1="192" x2="144" y2="204"/>'
    '<line id="x" x1="20" y1="20" x2="220" y2="220" stroke="#D48A1F" stroke-width="18" stroke-dasharray="290" stroke-dashoffset="290"/></svg>'
    '<div id="t2" class="abs h amber" style="left:80px;top:560px;font-size:84px">tarihe karışıyor.</div>'
    '<div id="a" class="abs sub" style="left:80px;top:760px;width:900px">Aşırı yükte artık cıvata kopmuyor:</div>'
    '<div id="b1" class="abs sub" style="left:80px;top:880px;width:900px;font-size:50px"><span class="amber">—</span> Kavramalar volanları ayırıyor</div>'
    '<div id="b2" class="abs sub" style="left:80px;top:980px;width:900px;font-size:50px"><span class="amber">—</span> Piston frenleniyor</div>'
    '<div id="b3" class="abs sub" style="left:80px;top:1080px;width:900px;font-size:50px"><span class="amber">—</span> Makine hızla yeniden çalışıyor</div>'
    + FOOT,
    "pop('t',t,0,0.35);fade('b',t,0.2,0.3);"
    "document.getElementById('x').setAttribute('stroke-dashoffset',290*(1-eo(p(t,1.0,0.3))));"
    "inUp('t2',t,1.1);inUp('a',t,1.8);inUp('b1',t,2.3);inUp('b2',t,2.8);inUp('b3',t,3.3);")))

# S5 Sensörler (4.5 sn)
scenes.append(("s5", 4.5, doc(
    KICK.format("Yapay zekâ destekli kontrol") +
    '<div id="t" class="abs h" style="left:80px;top:330px;font-size:96px">Makine yükü<br>hissediyor</div>'
    '<svg id="g" class="abs" style="left:60px;top:600px" width="960" height="380" viewBox="0 0 920 360" fill="none">'
    '<line x1="40" y1="320" x2="900" y2="320" stroke="#5B5F63" stroke-width="4"/><line x1="40" y1="320" x2="40" y2="20" stroke="#5B5F63" stroke-width="4"/>'
    '<line x1="40" y1="80" x2="900" y2="80" stroke="#D48A1F" stroke-width="4" stroke-dasharray="14 10"/>'
    '<text x="900" y="60" text-anchor="end" font-family="Plex Mono" font-size="28" fill="#D48A1F">tıkanma sınırı</text>'
    '<path id="cv" d="M40 260 C110 240 160 280 230 252 S350 230 400 246 S500 262 560 228 S660 170 700 140 S760 100 790 92" stroke="#F2EEE5" stroke-width="8" stroke-dasharray="1100" stroke-dashoffset="1100"/>'
    '<circle id="dot" cx="790" cy="92" r="16" fill="#D48A1F" opacity="0"/></svg>'
    '<div id="l1" class="abs sub" style="left:80px;top:1010px;width:900px;font-size:50px"><b>Sınıra gelmeden rotor kendiliğinden ayrılıyor.</b></div>'
    '<div id="l2" class="abs sub" style="left:80px;top:1170px;width:900px">Balya ağırlığı ±%2: 550 kg\'da sadece ±11 kg.</div>'
    + FOOT,
    "pop('t',t,0,0.35);fade('g',t,0.2,0.2);"
    "document.getElementById('cv').setAttribute('stroke-dashoffset',1100*(1-eo(p(t,0.3,1.3))));"
    "document.getElementById('dot').setAttribute('opacity',p(t,1.55,0.15));"
    "inUp('l1',t,1.8);inUp('l2',t,2.9);")))

# S6 Düğüm (3 sn)
scenes.append(("s6", 3.0, doc(
    KICK.format("Yeni düğümleyici") +
    '<div id="t" class="abs h" style="left:80px;top:330px;font-size:96px">Düğüm bile<br>yenilendi</div>'
    '<div id="n" class="abs h amber" style="left:80px;top:610px;font-size:260px">%0</div>'
    '<div id="l1" class="abs sub" style="left:80px;top:900px;width:900px;font-size:50px"><b>İp, düğümden sonra dayanımının ~%70\'ini koruyor.</b></div>'
    '<div id="l2" class="abs sub" style="left:80px;top:1080px;width:900px">İp artığı: sıfır.</div>'
    + FOOT,
    "pop('t',t,0,0.35);fade('n',t,0.2,0.15);document.getElementById('n').textContent='%'+Math.round(70*eo(p(t,0.2,1.0)));"
    "inUp('l1',t,1.0);inUp('l2',t,1.9);")))

# S7 Kapanış (4 sn)
ph2, hh2 = photo_tag(P_MEDAL, 330, "ph")
scenes.append(("s7", 4.0, doc(
    KICK.format("Tasarımcı gözüyle") + ph2 +
    f'<div id="t" class="abs h" style="left:80px;top:{330+hh2+60}px;font-size:84px">Bizce asıl yenilik<br><span class="amber">70 ton</span> değil.</div>'
    f'<div id="l1" class="abs sub" style="left:80px;top:{330+hh2+280}px;width:900px">Neden mi? Tüm ayrıntılar profildeki gönderide.</div>'
    + FOOT,
    "inUp('ph',t,0,0.35,80);pop('t',t,0.3,0.4);inUp('l1',t,1.6);")))


def frames_preview(names_times):
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": W, "height": H})
        for name, t in names_times:
            html = dict((n, h) for n, _, h in scenes)[name]
            pg.set_content(html, wait_until="load")
            pg.evaluate(f"render({t})")
            pg.screenshot(path=str(OUT / f"onizleme_{name}_{t}.jpg"), type="jpeg", quality=92)
        b.close()


def render_all():
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": W, "height": H})
        files = []
        for name, dur, html in scenes:
            pg.set_content(html, wait_until="load")
            pg.wait_for_timeout(200)
            n = round(dur * FPS)
            tmp = OUT / f"{name}.tmp.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                                   "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                                   "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)], stdin=subprocess.PIPE)
            for f in range(n):
                pg.evaluate(f"render({f / FPS})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            assert ff.wait() == 0, name
            final = OUT / f"{name}.mp4"
            os.replace(tmp, final)
            files.append(final)
        b.close()
    (OUT / "liste.txt").write_text("".join(f"file '{f}'\n" for f in files))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(OUT / "liste.txt"),
                    "-c", "copy", str(OUT / "video_sessiz.mp4")], check=True)
    print("toplam sn:", sum(d for _, d, _ in scenes))


if __name__ == "__main__":
    if sys.argv[1:] == ["onizleme"]:
        frames_preview([("s1", 3.0), ("s2", 3.5), ("s3", 4.5), ("s4", 4.2), ("s5", 4.2), ("s6", 2.8), ("s7", 3.8)])
    else:
        render_all()
