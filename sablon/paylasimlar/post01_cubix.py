"""Paylaşım 1: Claas CUBIX (Agritechnica 2025 altın madalya)."""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from build import page, photo, render

N = 8
P_COVER = "/home/claude/work/foto/1057469.jpg"   # rozetsiz
P_MEDAL = "/home/claude/work/foto/1057468.jpg"   # altın madalya rozetli
K = "CLAAS CUBIX"

# --- Şema: güç akışı (basitleştirilmiş, ölçeksiz) ---
SVG_DRIVE = """
<svg viewBox="0 0 920 650" width="920" height="650" xmlns="http://www.w3.org/2000/svg"
 font-family="Plex Mono" fill="none" stroke="#17191B" stroke-width="3">
 <defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse">
 <path d="M0 0 L10 5 L0 10 z" fill="#17191B" stroke="none"/></marker></defs>
 <rect x="0" y="20" width="250" height="96" fill="#FBF8F2"/>
 <text x="125" y="60" text-anchor="middle" font-size="22" fill="#17191B" stroke="none" font-weight="600">TRAKTÖR</text>
 <text x="125" y="90" text-anchor="middle" font-size="22" fill="#17191B" stroke="none" font-weight="600">KUYRUK MİLİ</text>
 <line x1="250" y1="68" x2="338" y2="68" marker-end="url(#ar)"/>
 <rect x="345" y="10" width="575" height="116" fill="#17191B"/>
 <text x="632" y="56" text-anchor="middle" font-size="24" fill="#F2EEE5" stroke="none" font-weight="600">ANA ŞANZIMAN</text>
 <text x="632" y="94" text-anchor="middle" font-size="20" fill="#C9C4B8" stroke="none">çeki okunun içinde · dümdüz güç akışı</text>
 <line x1="520" y1="126" x2="300" y2="214" stroke-dasharray="10 8"/>
 <line x1="745" y1="126" x2="640" y2="214" stroke-dasharray="10 8"/>
 <text x="350" y="160" font-size="19" fill="#6E7174" stroke="none">kayış</text>
 <text x="715" y="172" font-size="19" fill="#6E7174" stroke="none">kayış</text>
 <circle cx="300" cy="300" r="86" fill="#F2EEE5" stroke="#D48A1F" stroke-width="10"/>
 <circle cx="300" cy="300" r="14" fill="#17191B" stroke="none"/>
 <text x="300" y="250" text-anchor="middle" font-size="20" fill="#17191B" stroke="none" font-weight="600">VOLAN 1</text>
 <text x="300" y="352" text-anchor="middle" font-size="19" fill="#17191B" stroke="none">202 kg</text>
 <circle cx="640" cy="300" r="86" fill="#F2EEE5" stroke="#D48A1F" stroke-width="10"/>
 <circle cx="640" cy="300" r="14" fill="#17191B" stroke="none"/>
 <text x="640" y="250" text-anchor="middle" font-size="20" fill="#17191B" stroke="none" font-weight="600">VOLAN 2</text>
 <text x="640" y="352" text-anchor="middle" font-size="19" fill="#17191B" stroke="none">202 kg</text>
 <text x="470" y="292" text-anchor="middle" font-size="26" fill="#D48A1F" stroke="none" font-weight="600">1.650</text>
 <text x="470" y="322" text-anchor="middle" font-size="19" fill="#6E7174" stroke="none">devir/dk</text>
 <line x1="300" y1="386" x2="300" y2="430"/>
 <line x1="640" y1="386" x2="640" y2="430"/>
 <rect x="150" y="430" width="640" height="70" fill="#FBF8F2"/>
 <text x="470" y="474" text-anchor="middle" font-size="20" fill="#17191B" stroke="none" font-weight="600">ELEKTROHİDROLİK KAVRAMALAR</text>
 <line x1="470" y1="500" x2="470" y2="540" marker-end="url(#ar)"/>
 <text x="470" y="568" text-anchor="middle" font-size="19" fill="#6E7174" stroke="none">her ünite kendi kavramasıyla devreye girer</text>
 <rect x="40" y="590" width="250" height="60" fill="#17191B"/>
 <text x="165" y="628" text-anchor="middle" font-size="22" fill="#F2EEE5" stroke="none" font-weight="600">PİSTON</text>
 <rect x="345" y="590" width="250" height="60" fill="#17191B"/>
 <text x="470" y="628" text-anchor="middle" font-size="22" fill="#F2EEE5" stroke="none" font-weight="600">ROTOR</text>
 <rect x="650" y="590" width="250" height="60" fill="#17191B"/>
 <text x="775" y="628" text-anchor="middle" font-size="22" fill="#F2EEE5" stroke="none" font-weight="600">TIRMIK</text>
</svg>"""

SVG_BOLT = """
<svg viewBox="0 0 240 240" width="190" height="190" xmlns="http://www.w3.org/2000/svg" fill="none" stroke="#17191B" stroke-width="6">
 <polygon points="70,40 170,40 190,75 170,110 70,110 50,75" fill="#FBF8F2"/>
 <rect x="96" y="110" width="48" height="110" fill="#FBF8F2"/>
 <path d="M96 160 L112 170 L96 180"/><path d="M144 160 L128 170 L144 180"/>
 <line x1="96" y1="128" x2="144" y2="140"/><line x1="96" y1="196" x2="144" y2="208"/>
 <line x1="20" y1="20" x2="220" y2="220" stroke="#D48A1F" stroke-width="16"/>
</svg>"""

SVG_TORQUE = """
<svg viewBox="0 0 920 300" width="920" height="300" xmlns="http://www.w3.org/2000/svg" font-family="Plex Mono" fill="none">
 <line x1="60" y1="260" x2="900" y2="260" stroke="#17191B" stroke-width="3"/>
 <line x1="60" y1="260" x2="60" y2="16" stroke="#17191B" stroke-width="3"/>
 <text x="72" y="36" font-size="19" fill="#6E7174">zorlanma (tork)</text>
 <text x="840" y="290" font-size="19" fill="#6E7174">zaman</text>
 <line x1="60" y1="70" x2="900" y2="70" stroke="#D48A1F" stroke-width="3" stroke-dasharray="12 9"/>
 <text x="890" y="56" font-size="19" fill="#D48A1F" text-anchor="end">tıkanma sınırı</text>
 <path d="M60 205 C120 188 160 220 220 198 S330 180 380 193 S470 206 520 180 S600 136 640 116 S690 90 712 82"
  stroke="#17191B" stroke-width="5"/>
 <circle cx="712" cy="82" r="11" fill="#D48A1F"/>
 <line x1="712" y1="82" x2="712" y2="260" stroke="#17191B" stroke-width="2" stroke-dasharray="4 6"/>
 <text x="728" y="140" font-size="20" fill="#17191B" font-weight="600">sınıra gelmeden</text>
 <text x="728" y="166" font-size="20" fill="#17191B" font-weight="600">rotor ayrılır</text>
 <text x="70" y="290" font-size="17" fill="#6E7174">temsili grafik</text>
</svg>"""

slides = []

# 1 Kapak
slides.append(page(f"""
{photo(P_COVER, "Görsel: CLAAS")}
<h1 style="margin-top:44px">Saatte <span class="amber">70 ton</span> saman!</h1>
<p class="lead">Claas CUBIX, Agritechnica'nın iki altın madalyasından birini seri üretime geçmeden aldı. Sırrı ne?</p>
<p class="swipe">KAYDIR →</p>
""", dark=True, idx=1, total=N, kicker="Agritechnica 2025 · Altın madalya"))

# 2 Rakamlarla
slides.append(page("""
<h2>Rakamlarla CUBIX</h2>
<div class="grid">
 <div class="cell"><div class="num">70 t/sa</div><div class="lbl">dakikada 1 tondan fazla saman</div></div>
 <div class="cell"><div class="num">120×90 cm</div><div class="lbl">balya kesiti</div></div>
 <div class="cell"><div class="num">210 kg/m³</div><div class="lbl">sabit yoğunluk (en yüksek 235)</div></div>
 <div class="cell"><div class="num">±%2</div><div class="lbl">balya ağırlığı farkı, tartısız</div></div>
 <div class="cell"><div class="num">6</div><div class="lbl">düğümleyici, ip artığı sıfır</div></div>
 <div class="cell"><div class="num">2027</div><div class="lbl">seri üretim, son çeyrek</div></div>
</div>
<div class="box"><div class="t">Gözünüzde canlansın</div><p>2,45 m'lik bir balya ≈ 550 kg. Saatte 70 ton = dakikada 2 balyadan fazla.</p></div>
<p class="note" style="margin-top:18px">Değerler: Claas, 9 Kasım 2025. Balya örneği bizim hesabımız.</p>
""", idx=2, total=N, kicker=K))

# 3 Volanlar
slides.append(page(f"""
<h2>Gücün sırrı: iki volan</h2>
<div style="margin-top:34px">{SVG_DRIVE}</div>
<p class="body" style="font-size:31px;margin-top:26px">Volan, dönerken enerji biriktiren ağır bir teker. Piston samanı sıkıştırırken bu enerjiyi verir. Kalkışta önce volanlar sırayla, sonra piston, en son rotor devreye girer: traktörden çok daha az güç istenir.</p>
<p class="note" style="margin-top:10px">Basitleştirilmiş şema, ölçeksiz. Kaynak: Claas.</p>
""", idx=3, total=N, kicker=K, foot_note="Çizim"))

# 4 Sigorta cıvatası
slides.append(page(f"""
<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:40px">
 <h2 style="margin-top:0">Sigorta cıvatası<br>tarihe karışıyor</h2>{SVG_BOLT}
</div>
<p class="body">Klasik balya makinesinde aşırı yükte sigorta cıvatası kopar: makine korunur ama durur. CUBIX'te ise:</p>
<ul class="pts">
 <li>Volanlar, elektrohidrolik kavramalarla anında ayrılır.</li>
 <li>Piston aynı anda frenlenir.</li>
 <li>Yabancı cisim hasarı önlenir, makine hızla yeniden çalışır.</li>
</ul>
<div class="box"><div class="t">Akıllıca bir ayrıntı</div><p>Kapanırken piston belirli bir noktada durur. Yeniden çalışınca ilk hareketi boşta yapar, yük sonra gelir.</p></div>
""", idx=4, total=N, kicker=K))

# 5 Sensörler
slides.append(page(f"""
<h2>Makine yükü hissediyor</h2>
<div style="margin-top:28px">{SVG_TORQUE}</div>
<ul class="pts" style="margin-top:4px">
 <li>Sensörler şanzımanlardaki zorlanmayı anbean ölçer; yapay zekâ destekli yazılım balyanın sıkılığını ve boyunu ayarlar.</li>
 <li>Tıkanma yaklaşınca rotor ve toplayıcı kendiliğinden ayrılır. Claas'a göre arıza duruşlarının %80'ine kadarı önlenir.</li>
 <li>Traktörün hızını da makine ayarlar. Sürücü yalnızca "en sıkı balya" ya da "en yüksek verim" seçer.</li>
</ul>
<div class="box"><div class="t">Neden önemli?</div><p>±%2, 550 kg'lık balyada ±11 kg demek. Kamyon, yük sınırını aşmadan tam dolar.</p></div>
""", idx=5, total=N, kicker=K))

# 6 Düğüm
slides.append(page("""
<h2>Düğüm bile yeniden tasarlandı</h2>
<p class="body">Claas'ın balya hikâyesi 1921'deki düğüm kancası patentiyle başladı. Şimdi düğümü baştan düşündüler.</p>
<div class="grid" style="grid-template-columns:1fr 1fr 1fr;margin-top:34px">
 <div class="cell" style="border-right:2px solid var(--rule)"><div class="num">~%70</div><div class="lbl">ipin düğümden sonra koruduğu dayanım</div></div>
 <div class="cell" style="padding-left:28px;border-right:2px solid var(--rule)"><div class="num">2</div><div class="lbl">her bağlamada atılan ilmek</div></div>
 <div class="cell" style="padding-left:28px"><div class="num">0</div><div class="lbl">ip artığı</div></div>
</div>
<div class="box"><div class="t">Örnekle</div><p>100 kg taşıyan ip, düğümden sonra da ~70 kg taşır. Claas'a göre bu, yaygın Deering tipinden belirgin şekilde iyi.</p></div>
<p class="body">Sonuç: aynı iple daha sıkı balya ya da daha ucuz ip.</p>
""", idx=6, total=N, kicker=K))

# 7 Tasarımcı Gözüyle
slides.append(page("""
<h2 style="margin-top:52px">Bizce asıl yenilik<br><span class="amber">70 ton</span> değil.</h2>
<p class="body" style="margin-top:32px">Balya makinesini yıllarca bir cıvata korudu: kopar, makine durur. CUBIX bu işi sensörlere ve yazılıma veriyor; sorunu olmadan görüp önlem alıyor.</p>
<p class="body">Ağırlıkta da aynı fikir: Tartı yok, makine yükü hissederek balyayı tutturuyor.</p>
<div class="box"><div class="t">Türkiye'de olur mu?</div><p>Claas'ın ürün müdürüne göre 250 beygirlik traktör yetiyor, tam verim için 400 beygir ve üstü gerekiyor: büyük işletme ve yüklenici makinesi. Ama "sigorta cıvatası yerine akıllı kavrama" fikri, yerli üreticilerin küçük makinelerine de taşınabilir.</p></div>
""", idx=7, total=N, kicker="Tasarımcı gözüyle"))

# 8 Kapanış
slides.append(page(f"""
{photo(P_MEDAL, "Görsel: CLAAS")}
<h2 style="margin-top:40px;font-size:58px">Sizce büyük kare balya Türkiye'de ne zaman yaygınlaşır?</h2>
<p class="lead" style="font-size:32px">Yorumlarda buluşalım! Ödüllü tarım makinelerini herkesin anlayacağı dille anlatıyoruz. Kaydet, takip et.</p>
<p class="note" style="margin-top:22px;color:#9EA2A6">Kaynaklar: Claas basın bülteni, 9 Kasım 2025 · DLG, Agritechnica Innovation Award 2025 kazananları · Grainews, Claas ürün müdürü D. Moersch ile görüşme</p>
""", dark=True, idx=8, total=N, kicker="Agritechnica 2025 · Altın madalya"))

if __name__ == "__main__":
    render(slides, sys.argv[1] if len(sys.argv) > 1 else "/home/claude/work/out/post01")
    print("ok")
