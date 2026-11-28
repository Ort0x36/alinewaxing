"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande, frase do que é, a foto real da Aline (post "Hi, I'm Aline") num arco, selos verdadeiros (Booksy 5.0 com 149 avaliações, Meath Street)."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE))
from logo import LOGO
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600&family=Sacramento&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;font-family:Lexend,sans-serif;color:#2E0718;background:#FFF7F3;position:relative}}
.sol{{position:absolute;right:-120px;top:-160px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,#FFE1B5 0%,rgba(255,225,181,0) 68%)}}
.rosa{{position:absolute;left:-140px;bottom:-220px;width:520px;height:520px;border-radius:50%;background:#FBE4EC}}
.logo{{position:absolute;left:60px;top:40px;width:430px}} .logo svg{{width:100%;height:auto;display:block}}
h1{{position:absolute;left:66px;top:300px;width:600px;font-weight:600;font-size:50px;line-height:1.08;color:#5E0B33;letter-spacing:-.01em}}
.s{{position:absolute;left:66px;top:430px;font-family:Sacramento;font-size:52px;color:#B0125E}}
.selos{{position:absolute;left:66px;top:520px;display:flex;gap:14px}}
.selo{{background:#fff;border:2px solid #F7CFDD;border-radius:999px;padding:10px 20px;font-weight:500;font-size:23px;color:#5E0B33}}
.selo b{{color:#F59E0B;letter-spacing:2px}}
.arco{{position:absolute;right:70px;top:46px;width:420px;height:540px;border-radius:999px 999px 36px 36px;overflow:hidden;box-shadow:0 30px 50px -28px rgba(94,11,51,.6)}}
.arco img{{width:100%;height:100%;object-fit:cover;object-position:30% 20%}}
.mel{{position:absolute;left:-2%;top:-4px;width:104%}}
.tag{{position:absolute;right:340px;top:150px;background:#F59E0B;border-radius:20px;padding:12px 18px;font-weight:600;font-size:21px;transform:rotate(-5deg);line-height:1.2}}
.tag span{{display:block;font-family:Sacramento;font-weight:400;font-size:34px;color:#5E0B33}}
</style></head><body><div class="sol"></div><div class="rosa"></div>
<div class="logo">{LOGO}</div>
<h1>Waxing specialist in The Liberties, Dublin 8</h1>
<div class="s">Smooth skin, happy you!</div>
<div class="selos"><div class="selo"><b>★★★★★</b> 5.0 · 149 reviews on Booksy</div></div>
<div class="arco"><img src="{IMG}/aline.jpg"><svg class="mel" viewBox="0 0 440 120"><defs><linearGradient id="m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFC24A"/><stop offset="1" stop-color="#E9870B"/></linearGradient></defs><path d="M30 8 Q220 -6 410 8 L410 22 Q396 30 392 48 Q388 66 380 48 Q374 30 352 30 Q330 30 326 58 Q322 92 312 60 Q306 32 280 30 Q250 28 246 40 Q240 54 232 40 Q226 28 196 28 Q160 28 154 70 Q150 104 140 70 Q134 30 106 30 Q80 30 76 46 Q72 60 64 46 Q56 30 30 22Z" fill="url(#m)"/></svg></div>

<div class="tag"><span>Honey hot wax</span>Vegan · Hollywood Brazilian</div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
