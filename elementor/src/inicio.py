"""Nuevo Inicio (Bloque 2) — plantilla de Elementor + vista previa.

Uso:  python3 elementor/src/inicio.py
Genera:
  elementor/plantillas/12-inicio.json   (importar en Elementor → Plantillas → Importar)
  prototipo/inicio-v2.html               (vista previa autocontenida con header y footer simulados)

Cada sección es un contenedor de Elementor con un widget HTML. El primer widget
("Estilos y animaciones") lleva el CSS y el JS de toda la página: no lo borres.
Los textos se editan directamente en el HTML de cada sección.
"""
import base64, hashlib, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
WHATSAPP = "https://wa.me/525543577104"
CONTACTO = "/contactanos/#formulario"

SVG = (ROOT / "brand/logos/dmv-logo-primary-white.svg").read_text()
SYMBOL = re.findall(r'<path[^>]*\sd="([^"]+)"', SVG)[:3]          # símbolo DMV (3 trazos)
LOGO_PATHS = re.findall(r'<path[^>]*\sd="([^"]+)"', SVG)          # logo completo (vista previa)

ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91A9.85 9.85 0 0 0 12.04 2Zm5.8 14.1c-.25.69-1.44 1.33-2 1.38-.51.05-1.16.07-1.87-.12-.43-.14-.98-.32-1.69-.62-2.97-1.28-4.91-4.27-5.06-4.47-.15-.2-1.21-1.61-1.21-3.07 0-1.46.77-2.18 1.04-2.48.27-.3.59-.37.79-.37h.57c.18 0 .43-.07.67.51.25.59.84 2.05.91 2.2.07.15.12.32.02.52-.1.2-.15.32-.3.49-.15.17-.31.39-.44.52-.15.15-.3.31-.13.6.17.3.77 1.27 1.65 2.05 1.13 1.01 2.09 1.32 2.39 1.47.3.15.47.12.64-.07.17-.2.74-.86.94-1.16.2-.3.39-.25.67-.15.27.1 1.73.82 2.03.97.3.15.49.22.57.35.07.12.07.71-.18 1.4Z"/></svg>'

def btn(text, url, kind, icon=ARROW, ext=False):
    t = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="dh-btn dh-btn--{kind}" href="{url}"{t}><span class="dh-btn-t">{text}</span><span class="dh-arw">{icon}</span></a>'

UPLOADS = "https://dmvpremixes.com/wp-content/uploads/"
def photo(file, alt, label, cls=""):
    """Foto con respaldo: si el archivo aún no está en Medios, se ve un degradado de marca con la etiqueta."""
    return (f'<div class="dh-img {cls}" data-img><span class="dh-img-ph" aria-hidden="true">Foto · {label}</span>'
            f'<img src="{UPLOADS}{file}" alt="{alt}" loading="lazy" decoding="async" onerror="this.remove()"></div>')

def symbol_svg(cls, pattern_color):
    pid = "p" + hashlib.md5(cls.encode()).hexdigest()[:6]
    paths = "".join(f'<path d="{d}"/>' for d in SYMBOL)
    return (f'<svg class="{cls}" viewBox="0 0 248.1 207.64" aria-hidden="true" focusable="false">'
            f'<defs><pattern id="{pid}" width="7" height="7" patternUnits="userSpaceOnUse">'
            f'<circle cx="3.5" cy="3.5" r="1.45" fill="{pattern_color}"/></pattern></defs>'
            f'<g fill="url(#{pid})">{paths}</g></svg>')

# ------------------------------------------------------------------ CSS
CSS = r"""
.dh{--rb:#195DE4;--sg:#E9E6DF;--cs:#8798B2;--tg:#5A5154;--cb:#1C1B17;--ws:#F6F7F2;
  --pad:clamp(20px,4.4vw,64px);--max:1360px;--ease:cubic-bezier(.22,1,.36,1);
  font-family:Archivo,sans-serif;color:var(--cb);-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;position:relative;overflow-x:clip;}
.dh *,.dh *::before,.dh *::after{box-sizing:border-box;}
:where(.dh) :is(h1,h2,h3,p,ol,ul,li,blockquote,figure){margin:0;padding:0;}
:where(.dh) :is(ol,ul){list-style:none;}
.dh a{text-decoration:none;color:inherit;}
.dh-wrap{max-width:var(--max);margin:0 auto;padding:0 var(--pad);}
.dh-display{font-family:Rinter,Archivo,sans-serif;font-weight:400;letter-spacing:-.025em;line-height:1.02;}
.dh-eyebrow{display:block;font-size:13px;line-height:1.4;color:var(--rb);border-top:1px solid rgba(25,93,228,.28);padding-top:14px;}
.dh-method .dh-eyebrow,.dh-close .dh-eyebrow{color:var(--ws);border-top-color:rgba(246,247,242,.28);}
.dh-h2{font-size:48px;line-height:1.12;letter-spacing:-.5px;color:var(--rb);text-wrap:balance;}
.dh-method .dh-h2,.dh-close .dh-h2{color:var(--ws);}
.dh-lead{font-size:16px;line-height:1.6;color:var(--tg);}
.dh-sec{padding:clamp(104px,12vw,176px) 0;position:relative;}
.dh-inset{margin:clamp(24px,3vw,48px) clamp(8px,1.1vw,16px);border-radius:clamp(22px,2.6vw,40px);overflow:clip;}

/* Botones */
.dh-btn{position:relative;display:inline-flex;align-items:center;justify-content:space-between;gap:16px;height:52px;padding:0 6px 0 24px;border-radius:999px;font:400 14px/1 Archivo,sans-serif;overflow:hidden;isolation:isolate;transition:color .5s var(--ease),box-shadow .5s var(--ease);white-space:nowrap;}
.dh-btn::before{content:"";position:absolute;inset:-1px;border-radius:inherit;background:var(--fill);transform:translateY(102%);transition:transform .6s var(--ease);z-index:-1;}
.dh-btn:hover::before,.dh-btn:focus-visible::before{transform:none;}
.dh-arw{flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--chip);color:var(--chipc);transition:transform .6s var(--ease),background .5s,color .5s;}
.dh-arw svg{width:15px;height:15px;}
.dh-btn.dh-btn--light{background:var(--ws);color:var(--cb);--fill:var(--cb);--chip:var(--rb);--chipc:var(--ws);}
.dh-btn.dh-btn--light:hover,.dh-btn.dh-btn--light:focus-visible{color:var(--ws);}
.dh-btn.dh-btn--ghost,.dh-btn.dh-btn--wa{color:var(--ws);box-shadow:inset 0 0 0 1px rgba(246,247,242,.42);--fill:var(--ws);--chip:rgba(246,247,242,.14);--chipc:var(--ws);}
.dh-btn.dh-btn--ghost:hover,.dh-btn.dh-btn--wa:hover{color:var(--cb);}
.dh-btn.dh-btn--ghost:hover .dh-arw,.dh-btn.dh-btn--wa:hover .dh-arw{background:var(--rb);}
.dh-btn.dh-btn--blue{background:var(--rb);color:var(--ws);--fill:var(--cb);--chip:var(--ws);--chipc:var(--rb);}
.dh-btn.dh-btn--blue:hover{color:var(--ws);}
.dh-btn.dh-btn--line{color:var(--cb);box-shadow:inset 0 0 0 1px rgba(28,27,23,.22);--fill:var(--cb);--chip:var(--cb);--chipc:var(--ws);}
.dh-btn.dh-btn--line:hover{color:var(--ws);}
.dh-btn.dh-btn--line:hover .dh-arw{background:var(--rb);}
.dh-btn.dh-btn--dark-ghost{color:var(--ws);box-shadow:inset 0 0 0 1px rgba(246,247,242,.28);--fill:var(--rb);--chip:var(--rb);--chipc:var(--ws);}
.dh-btn.dh-btn--dark-ghost:hover .dh-arw{background:var(--ws);color:var(--rb);}
.dh-btns{display:flex;flex-wrap:wrap;gap:12px;}
.dh-link{display:inline-flex;align-items:center;gap:14px;font-size:15px;line-height:1.4;}
.dh-link .dh-arw{--chip:var(--rb);--chipc:var(--ws);width:40px;height:40px;}
.dh-link:hover .dh-arw{background:var(--ws);color:var(--rb);}
.dh-c3 .dh-link:hover .dh-arw{background:var(--cb);color:var(--ws);}
.dh-c1 .dh-link .dh-arw{--chip:var(--ws);--chipc:var(--rb);}
.dh-c1 .dh-link:hover .dh-arw{background:var(--cb);color:var(--ws);}

/* Fotos (con parallax suave) */
.dh-img{position:relative;overflow:hidden;background:radial-gradient(120% 90% at 20% 10%,rgba(246,247,242,.22),transparent 60%),linear-gradient(150deg,var(--cs),var(--rb));border-radius:clamp(20px,2.2vw,32px);}
.dh-img img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.16);will-change:transform;}
.dh-img-ph{position:absolute;left:20px;bottom:18px;font-size:13px;color:rgba(246,247,242,.8);}

/* ===== 1 · Hero (estética original: centrado, azul con degradado) */
.dh-hero{position:relative;background:var(--rb);color:var(--ws);overflow:clip;isolation:isolate;text-align:center;padding-bottom:36px;box-sizing:border-box;display:flex;flex-direction:column;min-height:90vh;min-height:90svh;}
.dh-hero::before{content:"";position:absolute;inset:0;z-index:-3;background:linear-gradient(180deg,rgba(28,27,23,.28) 0%,rgba(246,247,242,.24) 100%);}
.dh-hero-canvas{position:absolute;inset:0;width:100%;height:100%;z-index:-1;display:block;}
.dh-hero-bg{position:absolute;inset:-10%;z-index:-2;pointer-events:none;filter:blur(48px);}
.dh-hero-bg i{position:absolute;border-radius:50%;will-change:transform;}
.dh-hero-bg i:nth-child(1){width:60vw;height:60vw;left:-12%;top:-22%;background:radial-gradient(circle,rgba(135,152,178,.85),transparent 62%);animation:dh-f1 16s ease-in-out infinite alternate;}
.dh-hero-bg i:nth-child(2){width:50vw;height:50vw;right:-8%;top:0;background:radial-gradient(circle,rgba(246,247,242,.2),transparent 62%);animation:dh-f2 19s ease-in-out infinite alternate;}
.dh-hero-bg i:nth-child(3){width:64vw;height:64vw;left:18%;bottom:-42%;background:radial-gradient(circle,rgba(135,152,178,.55),transparent 62%);animation:dh-f3 22s ease-in-out infinite alternate;}
.dh-hero-bg i:nth-child(4){width:40vw;height:40vw;left:55%;top:38%;background:radial-gradient(circle,rgba(25,93,228,1),transparent 62%);animation:dh-f1 18s ease-in-out infinite alternate-reverse;}
.dh-hero-bg i:nth-child(5){width:34vw;height:34vw;left:5%;top:45%;background:radial-gradient(circle,rgba(25,93,228,.85),transparent 62%);animation:dh-f2 24s ease-in-out infinite alternate-reverse;}
@keyframes dh-f1{to{transform:translate3d(26vw,20vh,0) scale(1.25);}}
@keyframes dh-f2{to{transform:translate3d(-30vw,24vh,0) scale(.85);}}
@keyframes dh-f3{to{transform:translate3d(-20vw,-24vh,0) scale(1.2);}}
.dh-hero-in{position:relative;display:flex;flex-direction:column;align-items:center;max-width:1120px;flex:1 0 auto;justify-content:center;width:100%;padding-top:calc(var(--logo-top) + var(--logo-h) + var(--logo-gap));padding-bottom:64px;will-change:transform;}
.dh-hero{--logo-h:120px;--logo-top:130px;--logo-gap:72px;}
.dh-hero .dh-eyebrow{border:0;padding:0;margin-bottom:20px;font-size:16px;color:rgba(246,247,242,.9);}
.dh-hero-h1{font-size:62px;line-height:1.12;letter-spacing:-1px;}
.dh-line{display:block;overflow:hidden;padding-bottom:.08em;margin-bottom:-.08em;}
.dh-line>span{display:block;}
.dh-hero-lead{max-width:600px;margin:22px auto 40px;text-wrap:balance;font-size:clamp(16px,1.25vw,18px);line-height:1.6;color:var(--ws);}
.dh-hero .dh-btns{justify-content:center;gap:20px;}
.dh-hero .dh-btn{width:240px;}
.dh-scroll{position:relative;display:grid;place-items:center;width:52px;height:52px;margin:0 auto;color:var(--ws);opacity:.85;transition:opacity .4s;}
.dh-scroll:hover{opacity:1;}
.dh-scroll svg{width:22px;height:22px;transform:rotate(90deg);animation:dh-bob 2.4s var(--ease) infinite;}
@keyframes dh-bob{0%,100%{translate:0 -3px}50%{translate:0 4px}}

/* ===== 2 · Franja de confianza */
.dh-trust{background:var(--cb);color:var(--ws);}
.dh-trust-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));max-width:1440px;}
.dh-stat{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;text-align:center;padding:52px 40px;border-left:1px solid rgba(246,247,242,.12);}
.dh-stat:first-child{border-left:0;}
.dh-stat-n{display:block;font-size:clamp(28px,2.6vw,38px);line-height:1;letter-spacing:-.02em;white-space:nowrap;}
.dh-stat-n em{font-style:normal;color:var(--cs);}
.dh-stat p:last-child{margin-top:16px;font-size:14px;line-height:1.5;color:rgba(246,247,242,.62);white-space:nowrap;}
.dh-dot{display:inline-block;width:.16em;height:.16em;border-radius:50%;background:var(--cs);margin:0 .24em;vertical-align:.28em;}

/* ===== Frase central (como el original) */
.dh-frase{background:var(--ws);padding-bottom:0;}
.dh-frase-t{max-width:1000px;margin:0 auto;text-align:center;font-size:48px;line-height:1.25;letter-spacing:-.5px;color:var(--tg);}

/* ===== 3 · Por qué DMV */
.dh-why{background:var(--ws);}
.dh-why-top{display:block;text-align:center;max-width:900px;margin:0 auto clamp(64px,7vw,104px);}
.dh-why-top .dh-lead,.dh-port-head .dh-lead,.dh-ind-head .dh-lead{margin-top:28px;}
.dh-why-body{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px clamp(40px,6vw,110px);align-items:stretch;}
.dh-why-body .dh-img{min-height:520px;}
.dh-why-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(40px,4vw,64px) clamp(24px,3vw,48px);align-content:center;}
.dh-why-item{position:relative;padding-top:28px;}
.dh-why-item::before{content:"";position:absolute;left:0;top:0;right:0;height:1px;background:rgba(28,27,23,.16);}
.dh-why-item::after{content:"";position:absolute;left:0;top:0;right:0;height:1px;background:var(--rb);transform:scaleX(0);transform-origin:left;transition:transform .9s var(--ease);}
.dh-why-item:hover::after{transform:scaleX(1);}
.dh-idx{display:block;font-size:12px;color:var(--rb);font-variant-numeric:tabular-nums;margin-bottom:clamp(24px,3vw,40px);}
.dh-why-item h3{font-family:Rinter,Archivo,sans-serif;font-weight:400;font-size:32px;line-height:1.12;letter-spacing:-.015em;margin-bottom:14px;}
.dh-why-item p{font-size:15px;line-height:1.6;color:var(--tg);}

/* Palabras que se revelan (Color Swipe Reveal, esencia DMV) */
.dh-w{transition:color .9s ease,filter .9s ease;}
html.dh-js .dh-words .dh-w:not(.on){color:var(--dh-t) !important;filter:blur(1.2px);}

/* ===== 4 · Cómo trabajamos */
.dh-method{background:var(--cb);color:var(--ws);}
.dh-method>.dh-wrap{position:relative;}
.dh-method-grid{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px clamp(40px,6vw,120px);align-items:start;}
.dh-method-side{position:sticky;top:140px;}
.dh-method-side .dh-h2{margin:0 0 28px;}
.dh-method-side .dh-lead{color:rgba(246,247,242,.64);margin-bottom:36px;max-width:440px;}
.dh-steps{position:relative;padding-left:clamp(28px,3vw,48px);}
.dh-rail{position:absolute;left:0;top:8px;bottom:8px;width:1px;background:rgba(246,247,242,.14);}
.dh-rail i{position:absolute;left:0;top:0;width:1px;height:100%;background:var(--rb);transform-origin:top;transform:scaleY(var(--p,0));}
.dh-step{position:relative;padding:clamp(28px,3.4vw,48px) 0;border-bottom:1px solid rgba(246,247,242,.1);transition:opacity .6s var(--ease);}
.dh-step:last-child{border-bottom:0;}
.dh-step::before{content:none;position:absolute;left:calc(-1 * clamp(28px,3vw,48px) - 4px);top:calc(clamp(28px,3.4vw,48px) + .55em);width:9px;height:9px;border-radius:50%;background:var(--cb);box-shadow:inset 0 0 0 1px rgba(246,247,242,.35);transition:background .5s,box-shadow .5s;}
.dh-step.on::before{background:var(--rb);box-shadow:0 0 0 6px rgba(25,93,228,.22);}
html.dh-js .dh-step{opacity:.32;}
html.dh-js .dh-step.on{opacity:1;}
.dh-step-n{font-family:Rinter,Archivo,sans-serif;font-size:14px;color:var(--cs);margin-bottom:18px;display:block;}
.dh-step h3{font-family:Rinter,Archivo,sans-serif;font-weight:400;font-size:32px;line-height:1.05;letter-spacing:-.02em;margin-bottom:16px;}
.dh-step p{font-size:16px;line-height:1.65;color:rgba(246,247,242,.7);max-width:520px;}

/* ===== 5 · Portafolio */
.dh-port{background:var(--ws);}
.dh-port-head{display:block;text-align:center;max-width:900px;margin:0 auto clamp(64px,7vw,104px);}
.dh-sols{border-top:1px solid rgba(28,27,23,.16);}
.dh-sol{position:relative;display:grid;grid-template-columns:72px minmax(0,1.25fr) minmax(0,1fr) 52px;align-items:center;gap:24px;padding:clamp(26px,2.6vw,38px) 0;border-bottom:1px solid rgba(28,27,23,.16);isolation:isolate;transition:color .5s var(--ease),padding .6s var(--ease);}
.dh-sol::before{content:"";position:absolute;inset:-1px calc(-1 * clamp(12px,1.6vw,24px));border-radius:18px;background:var(--rb);transform:scaleY(0);transform-origin:bottom;opacity:0;transition:transform .6s var(--ease),opacity .4s;z-index:-1;}
.dh-sol-n{font-size:12px;color:var(--rb);font-variant-numeric:tabular-nums;transition:color .5s;}
.dh-sol-t{font-family:Rinter,Archivo,sans-serif;font-size:32px;line-height:1.08;letter-spacing:-.02em;transition:transform .6s var(--ease);}
.dh-sol-d{font-size:15px;line-height:1.55;color:var(--tg);transition:color .5s;}
.dh-sol-a{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;box-shadow:inset 0 0 0 1px rgba(28,27,23,.2);transition:transform .6s var(--ease),background .5s,box-shadow .5s,color .5s;}
.dh-sol-a svg{width:16px;height:16px;}
@media (hover:hover){
 .dh-sol:hover{color:var(--ws);}
 .dh-sol:hover::before{transform:none;opacity:1;}
 .dh-sol:hover .dh-sol-n,.dh-sol:hover .dh-sol-d{color:rgba(246,247,242,.85);}
 .dh-sol:hover .dh-sol-a{background:var(--ws);color:var(--rb);box-shadow:none;}
}
.dh-port-more{display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;margin-top:clamp(48px,5vw,72px);}
.dh-port-more p{font-size:15px;color:var(--tg);}

/* ===== 6 · Industrias (tarjetas apiladas, esencia DMV) */
.dh-ind{background:var(--sg);}
.dh-ind-head{display:block;text-align:center;max-width:900px;margin:0 auto clamp(64px,7vw,104px);}
.dh-cards{position:relative;}
.dh-card{position:sticky;top:calc(120px + var(--i) * 18px);margin-bottom:clamp(32px,4vw,64px);}
.dh-card:last-child{margin-bottom:0;}
.dh-card-in{position:relative;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);min-height:min(560px,calc(100vh - 220px));border-radius:clamp(22px,2.4vw,36px);overflow:hidden;background:var(--bg);color:var(--fg);transform-origin:50% 0;transform:scale(var(--s,1));filter:brightness(var(--b,1));will-change:transform;box-shadow:0 1px 0 rgba(28,27,23,.04),0 30px 60px -30px rgba(28,27,23,.25);}
.dh-card-txt{display:flex;flex-direction:column;padding:clamp(28px,3.6vw,56px);}
.dh-card-top{display:flex;justify-content:space-between;font-size:13px;opacity:.7;}
.dh-card h3{font-family:Rinter,Archivo,sans-serif;font-weight:400;font-size:32px;line-height:1.12;letter-spacing:-.03em;margin:auto 0 20px;padding-top:48px;}
.dh-card p{font-size:16px;line-height:1.6;max-width:420px;opacity:.82;margin-bottom:32px;}
.dh-card .dh-link{align-self:flex-start;}
.dh-card-art{position:relative;}
.dh-card-art .dh-img{position:absolute;inset:clamp(10px,1vw,14px);border-radius:clamp(16px,1.8vw,26px);}
.dh-card-art b{position:absolute;right:clamp(20px,3vw,44px);bottom:clamp(8px,1.6vw,20px);font-family:Rinter,Archivo,sans-serif;font-weight:400;font-size:clamp(90px,12vw,190px);line-height:1;letter-spacing:-.05em;opacity:.1;}
.dh-c1{--bg:var(--rb);--fg:var(--ws);}
.dh-c2{--bg:var(--cb);--fg:var(--ws);}
.dh-c3{--bg:var(--ws);--fg:var(--cb);}
.dh-c4{--bg:var(--cs);--fg:var(--ws);}
.dh-c5{--bg:var(--tg);--fg:var(--ws);}

/* ===== 7 · Acompañamiento técnico */
.dh-care{background:var(--ws);}
.dh-care-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px clamp(40px,7vw,128px);align-items:start;}
.dh-care-grid .dh-lead{margin:28px 0 40px;max-width:520px;}
.dh-care-list li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:20px;align-items:center;padding:22px 0;border-top:1px solid rgba(28,27,23,.14);font-size:16px;line-height:1.4;}
.dh-care-list li:last-child{border-bottom:1px solid rgba(28,27,23,.14);}
.dh-care-list li span{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:var(--rb);color:var(--ws);}
.dh-care-list svg{width:16px;height:16px;}

/* ===== 8 · Mensaje de la Dirección (tarjeta como la versión original) */
.dh-quote{background:var(--ws);padding-top:0;}
.dh-quote.dh-sec{padding-bottom:clamp(104px,12vw,176px);}
.dh-quote-card{max-width:1180px;margin:0 auto;text-align:center;background:#FFFFFF;border:1px solid var(--sg);border-radius:clamp(22px,2.4vw,32px);display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);overflow:hidden;}
.dh-quote-photo{position:relative;min-height:460px;}
.dh-quote-photo .dh-img{position:absolute;inset:12px;border-radius:clamp(16px,1.8vw,24px);}
.dh-quote-art{display:grid;place-items:center;}
.dh-quote-art svg{width:58%;height:auto;}
.dh-quote-body{display:flex;flex-direction:column;justify-content:center;padding:clamp(32px,4.4vw,64px);}
.dh-quote-mark{display:block;font-family:Rinter,Archivo,sans-serif;font-size:clamp(72px,7vw,110px);line-height:.6;color:var(--rb);margin-bottom:8px;}
.dh-quote blockquote p{max-width:820px;margin:0 auto;text-wrap:balance;font-family:Rinter,Archivo,sans-serif;font-weight:400;font-size:clamp(22px,2.2vw,30px);line-height:1.2;letter-spacing:-.02em;color:var(--cb);}
.dh-quote-foot{display:flex;align-items:center;justify-content:center;gap:16px;margin-top:clamp(32px,4vw,48px);padding-top:clamp(24px,3vw,32px);border-top:1px solid var(--sg);}
.dh-avatar{position:relative;flex:none;width:64px;height:64px;border-radius:50%;overflow:hidden;background:var(--sg);color:var(--tg);display:grid;place-items:center;font-family:Rinter,Archivo,sans-serif;font-size:18px;}
.dh-avatar img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}
.dh .dh-avatar img{inset:auto;left:50%;top:50%;width:170%;height:auto;max-width:none;object-fit:fill;transform:translate(-49%,-31%);}
.dh, .dh *{font-style:normal !important;}
.dh-who{font-size:15px;line-height:1.4;text-align:left;}
.dh-who b{display:block;font-weight:700;color:var(--cb);font-size:17px;}
.dh-who span{color:var(--cs);}
.dh-sig{margin-left:24px;width:clamp(90px,10vw,130px);color:var(--rb);}

/* ===== 10 · Cierre comercial */
.dh-close-wrap{background:var(--ws);padding-bottom:clamp(8px,1.1vw,16px);}
.dh-close{position:relative;background:var(--rb);color:var(--ws);padding:clamp(80px,10vw,160px) 0;isolation:isolate;}
.dh-close::before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(90% 120% at 100% 100%,rgba(28,27,23,.35),transparent 60%);}
.dh-close-art{position:absolute;right:-4%;bottom:-18%;width:min(56vw,720px);opacity:.5;z-index:-1;pointer-events:none;}
.dh-close .dh-h2{max-width:640px;margin:40px 0 20px;}
.dh-close .dh-lead{color:rgba(246,247,242,.84);max-width:560px;margin-bottom:36px;}

/* ===== Animaciones de entrada (solo con JS activo) */
html.dh-js .dh [data-r]{opacity:0;transform:translateY(28px);transition:opacity 1s var(--ease),transform 1.1s var(--ease);transition-delay:var(--d,0s);}
html.dh-js .dh [data-r].in{opacity:1;transform:none;}
html.dh-js .dh .dh-line>span{transform:translateY(105%);transition:transform 1.25s var(--ease);transition-delay:var(--d,0s);}
html.dh-js .dh .dh-lines.in .dh-line>span{transform:none;}
html.dh-js .dh .dh-why-item::before{transform:scaleX(0);transform-origin:left;transition:transform 1.2s var(--ease) var(--d,0s);}
html.dh-js .dh .dh-why-item.in::before{transform:none;}

/* ===== Tablet */
@media (max-width:1024px){
 .dh-why-body{grid-template-columns:1fr;}
 .dh-why-body .dh-img{min-height:0;aspect-ratio:16/10;}
 .dh-trust-grid{grid-template-columns:repeat(2,minmax(0,1fr));}
 .dh-stat:nth-child(3){border-left:0;}
 .dh-stat:nth-child(n+3){border-top:1px solid rgba(246,247,242,.12);}
 .dh-method-grid{grid-template-columns:1fr;}
 .dh-method-side{position:relative;top:0;}
 .dh-sol{grid-template-columns:56px minmax(0,1fr) 52px;}
 .dh-sol-d{grid-column:2;grid-row:2;margin-top:-10px;}
 .dh-sol-a{grid-column:3;grid-row:1/3;}
}
@media (min-width:768px) and (max-width:1024px){.dh-quote-card{grid-template-columns:minmax(0,4fr) minmax(0,6fr);}.dh-hero-h1{font-size:52px;}.dh-h2,.dh-frase-t{font-size:40px;}.dh-why-item h3,.dh-step h3,.dh-sol-t,.dh-card h3{font-size:28px;}}
/* ===== Celular */
@media (max-width:767px){
 .dh-hero{--logo-h:92px;--logo-top:96px;--logo-gap:48px;}
 .dh-hero-in{padding-bottom:40px;}
 .dh-hero{padding-bottom:28px;}
 .dh-btns{flex-direction:column;align-items:flex-start;}
 .dh-hero .dh-btns{align-items:center;}
 .dh-care-grid{grid-template-columns:1fr;}
 .dh-h2,.dh-frase-t{font-size:30px;}
 .dh-hero-h1{font-size:36px;}
 .dh-why-item h3,.dh-step h3,.dh-sol-t,.dh-card h3{font-size:24px;}
 .dh-why-grid{grid-template-columns:1fr;gap:40px;}
 .dh-why-body .dh-img{aspect-ratio:4/3;}
 .dh-idx{margin-bottom:20px;}
 .dh-stat{padding:28px 10px;}
 .dh-stat p:last-child{font-size:13px;}
 .dh-stat-n{font-size:24px;white-space:normal;}
 .dh-stat p:last-child{white-space:normal;font-size:12px;}
 .dh-sol{grid-template-columns:36px minmax(0,1fr) 44px;gap:14px;}
 .dh-sol-a{width:44px;height:44px;}
 .dh-card{top:calc(96px + var(--i) * 12px);}
 .dh-card-in{grid-template-columns:1fr;min-height:0;}
 .dh-card-art{order:-1;height:200px;}
 .dh-card h3{padding-top:32px;}
 .dh-card p{margin-bottom:24px;}
 .dh-quote-card{grid-template-columns:1fr;}
 .dh-quote-photo{min-height:0;aspect-ratio:4/3;}
 .dh-quote-foot{flex-direction:column;gap:10px;}
 .dh-who{text-align:center;}
 .dh-sig{margin:4px 0 0;width:96px;}
 .dh-avatar{width:52px;height:52px;}
 .dh-close-art{width:110vw;right:-30%;bottom:-6%;opacity:.28;}
}
@media (prefers-reduced-motion:reduce){
 .dh *,.dh *::before,.dh *::after{transition:none !important;animation:none !important;}
}
"""

# ------------------------------------------------------------------ JS
JS_EARLY = r"""(function(){var q=location.search;if(/elementor-preview|preview_id/.test(q)&&/elementor/.test(q))return;
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
document.documentElement.classList.add('dh-js');
setTimeout(function(){if(!window.__dhReady)document.documentElement.classList.remove('dh-js');},2500);})();"""

JS = r"""(function(){
function init(){
 if(window.__dhInit)return; window.__dhInit=true; window.__dhReady=true;
 var root=document.querySelector('.dh'); if(!root)return;
 var js=document.documentElement.classList.contains('dh-js');
 var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
 var $$=function(s){return Array.prototype.slice.call(document.querySelectorAll(s));};

 /* Entradas */
 var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -12% 0px'}):null;
 $$('.dh [data-r], .dh .dh-lines, .dh .dh-why-item').forEach(function(el){(io&&!el.closest('.dh-hero'))?io.observe(el):el.classList.add('in');});

 /* Palabras (Color Swipe Reveal) */
 var words=[];
 $$('.dh [data-words]').forEach(function(el){
  el.classList.add('dh-words');
  var w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,null),nodes=[],n;
  while((n=w.nextNode()))if(n.nodeValue.trim())nodes.push(n);
  var list=[];
  nodes.forEach(function(node){var f=document.createDocumentFragment();
   node.nodeValue.split(/(\s+)/).forEach(function(p){if(!p)return;if(/^\s+$/.test(p)){f.appendChild(document.createTextNode(p));return;}
    var s=document.createElement('span');s.className='dh-w';s.textContent=p;f.appendChild(s);list.push(s);});
   node.parentNode.replaceChild(f,node);});
  var A=[25,93,228,.42],B=[135,152,178,.6];list.forEach(function(sp,i){var t=list.length>1?i/(list.length-1):0;
   sp.style.setProperty('--dh-t','rgba('+A.map(function(v,j){var x=v+(B[j]-v)*t;return j<3?Math.round(x):x.toFixed(2);}).join(',')+')');});
  words.push({el:el,list:list});
 });

 /* Contadores */
 $$('.dh [data-count]').forEach(function(el){
  var end=+el.getAttribute('data-count'); if(!js||!io){return;} el.textContent='0';
  var o=new IntersectionObserver(function(es){if(!es[0].isIntersecting)return;o.disconnect();var t0=performance.now();
   (function f(t){var p=Math.min(1,(t-t0)/1600);p=1-Math.pow(1-p,4);el.textContent=Math.round(end*p);if(p<1)requestAnimationFrame(f);})(t0);},{threshold:.6});
  o.observe(el);
 });

 var steps=$$('.dh .dh-step'), rail=document.querySelector('.dh .dh-rail'), stepsBox=document.querySelector('.dh .dh-steps');
 var cards=$$('.dh .dh-card');

 function clamp(v){return v<0?0:v>1?1:v;}
 var px=document.querySelector('.dh [data-parallax]'), imgs=$$('.dh [data-img]');
 function frame(){
  var vh=window.innerHeight;
  if(px){var y=Math.max(0,window.scrollY);if(y<vh*1.2){px.style.transform='translate3d(0,'+(y*.35).toFixed(1)+'px,0)';px.style.opacity=Math.max(0,1-y/(vh*.75)).toFixed(3);}}
  imgs.forEach(function(bx){var im=bx.querySelector('img');if(!im)return;var r=bx.getBoundingClientRect();if(r.bottom<0||r.top>vh)return;var p=(r.top+r.height/2-vh/2)/vh;im.style.transform='translate3d(0,'+(p*-7).toFixed(2)+'%,0) scale(1.16)';});
  words.forEach(function(o){var r=o.el.getBoundingClientRect();var p=clamp((vh*.88-r.top)/(r.height+vh*.38));var k=Math.round(p*o.list.length);
   for(var i=0;i<o.list.length;i++)o.list[i].classList.toggle('on',i<k);});
  if(stepsBox){var r=stepsBox.getBoundingClientRect();var p=clamp((vh*.6-r.top)/r.height);if(rail)rail.style.setProperty('--p',p.toFixed(4));
   steps.forEach(function(s){var b=s.getBoundingClientRect();s.classList.toggle('on',b.top<vh*.62);});}
  for(var i=0;i<cards.length-1;i++){var a=cards[i].getBoundingClientRect(),b=cards[i+1].getBoundingClientRect();
   var p=clamp(1-(b.top-a.top)/a.height);var inn=cards[i].firstElementChild;
   inn.style.setProperty('--s',(1-p*.06).toFixed(4));inn.style.setProperty('--b',(1-p*.25).toFixed(4));}
 }
 var ticking=false;function onScroll(){if(!ticking){ticking=true;requestAnimationFrame(function(){ticking=false;frame();});}}
 if(!reduce){window.addEventListener('scroll',onScroll,{passive:true});window.addEventListener('resize',onScroll);frame();}

 hero(reduce);
}

/* Hero: partículas que se mezclan y forman el símbolo DMV */
function hero(reduce){
 var c=document.querySelector('.dh-hero-canvas'); if(!c||!c.getContext)return;
 var ctx=c.getContext('2d'), P=__SYMBOL__;
 var COLORS=['rgba(246,247,242,.95)','rgba(233,230,223,.75)','rgba(135,152,178,.95)','rgba(28,27,23,.55)'], W=[.52,.2,.2,.08];
 var parts=[],w=0,h=0,dpr=1,mx=-1e4,my=-1e4,vis=true,run=false,lastW=0,sp=0,mob=false,R=2;
 function pick(){var r=Math.random(),a=0;for(var i=0;i<W.length;i++){a+=W[i];if(r<a)return i;}return 0;}
 function build(){
  var b=c.getBoundingClientRect(); w=b.width; h=b.height; if(!w||!h)return;
  dpr=Math.min(window.devicePixelRatio||1,2); c.width=Math.round(w*dpr); c.height=Math.round(h*dpr); ctx.setTransform(dpr,0,0,dpr,0,0);
  mob=w<768; R=mob?1.1:1.35;
  var lh=parseFloat(getComputedStyle(c.parentNode).getPropertyValue('--logo-h'))||200, sh=lh, size=sh*248.1/207.64, sc=size/248.1;
  var cs=getComputedStyle(c.parentNode), lt=parseFloat(cs.getPropertyValue('--logo-top'))||130, hin=c.parentNode.querySelector('.dh-hero-in'), h1=hin&&hin.querySelector('h1'); if(h1){lt=Math.max(lt,hin.offsetTop+h1.offsetTop-(parseFloat(cs.getPropertyValue('--logo-gap'))||72)-sh);} var _u=0, cx=w/2, cy=lt+sh/2, ox=cx-size/2, oy=cy-sh/2;
  var off=document.createElement('canvas'); off.width=Math.ceil(size); off.height=Math.ceil(sh);
  var o=off.getContext('2d'); o.scale(sc,sc); P.forEach(function(d){o.fill(new Path2D(d));});
  var data=o.getImageData(0,0,off.width,off.height).data, step=mob?3.6:Math.max(3.8,size/40), old=parts; parts=[];
  var src=[[.05,.15],[.95,.1],[.1,.95],[.9,.9]];
  for(var y=step/2;y<off.height;y+=step)for(var x=step/2;x<off.width;x+=step){
   var jx=x+(Math.random()-.5)*step*.5, jy=y+(Math.random()-.5)*step*.5, ix=Math.min(off.width-1,Math.max(0,jx|0)), iy=Math.min(off.height-1,Math.max(0,jy|0));
   if(data[(iy*off.width+ix)*4+3]<140)continue;
   var k=pick(), s=src[k], q=old[parts.length];
   parts.push({hx:ox+jx,hy:oy+jy,x:q?q.x:w*s[0]+(Math.random()-.5)*w*.5,y:q?q.y:h*s[1]+(Math.random()-.5)*h*.5,vx:0,vy:0,k:k,
    sp:.018+Math.random()*.03,ph:Math.random()*6.283,dx:(Math.random()-.5),dy:-.3-Math.random()});
  }
  if(reduce)parts.forEach(function(p){p.x=p.hx;p.y=p.hy;});
 }
 function draw(t){
  ctx.clearRect(0,0,w,h);
  for(var g=0;g<COLORS.length;g++){ctx.fillStyle=COLORS[g];ctx.beginPath();
   for(var i=0;i<parts.length;i++){var p=parts[i];if(p.k!==g)continue;
    if(!reduce){
     var tx=p.hx+Math.cos(t*.0007+p.ph)*1.6+p.dx*sp*w*.35, ty=p.hy+Math.sin(t*.0009+p.ph)*1.6+p.dy*sp*h*.45;
     var ddx=p.x-mx, ddy=p.y-my, d2=ddx*ddx+ddy*ddy, rr=mob?0:110*110;
     if(d2<rr){var d=Math.sqrt(d2)||1,f=(1-d/110)*2.4;p.vx+=ddx/d*f;p.vy+=ddy/d*f;}
     p.vx+=(tx-p.x)*p.sp;p.vy+=(ty-p.y)*p.sp;p.vx*=.86;p.vy*=.86;p.x+=p.vx;p.y+=p.vy;}
    ctx.moveTo(p.x+R,p.y);ctx.arc(p.x,p.y,R,0,6.283);}
   ctx.fill();}
 }
 function loop(t){if(!vis){run=false;return;}draw(t);requestAnimationFrame(loop);}
 function start(){if(!run&&!reduce){run=true;requestAnimationFrame(loop);}}
 build(); lastW=w; if(reduce)draw(0); else start();
 var sec=c.parentNode;
 sec.addEventListener('pointermove',function(e){var b=c.getBoundingClientRect();mx=e.clientX-b.left;my=e.clientY-b.top;});
 sec.addEventListener('pointerleave',function(){mx=my=-1e4;});
 window.addEventListener('scroll',function(){var b=sec.getBoundingClientRect();sp=Math.max(0,Math.min(1,-b.top/b.height));},{passive:true});
 if('IntersectionObserver' in window)new IntersectionObserver(function(es){vis=es[0].isIntersecting;if(vis)start();}).observe(sec);
 var rt;window.addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){var b=c.getBoundingClientRect();if(Math.abs(b.width-lastW)>2){build();lastW=w;if(reduce)draw(0);}},180);});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();"""

# ------------------------------------------------------------------ SECCIONES (HTML)
CHECK = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 3v10M3 8h10" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'

def s_hero():
    return f"""<section class="dh dh-hero" id="inicio" aria-label="Presentación">
<div class="dh-hero-bg" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div><canvas class="dh-hero-canvas" aria-hidden="true"></canvas>
<div class="dh-wrap dh-hero-in" data-parallax>
 <h1 class="dh-display dh-hero-h1 dh-lines"><span class="dh-line"><span>Precisión en cada formulación</span></span></h1>
 <p class="dh-hero-lead" data-r style="--d:.3s">En DMV Premixes desarrollamos y suministramos premezclas nutricionales y funcionales a la medida para las industrias de alimentos, bebidas y nutrición animal.</p>
 <div class="dh-btns" data-r style="--d:.45s">{btn("Ver soluciones", "/soluciones/", "ghost")}{btn("Consulta una asesoría", CONTACTO, "ghost")}</div>
</div>
<a class="dh-scroll" href="#respaldo" aria-label="Bajar al contenido" data-r style="--d:.7s">{ARROW}</a>
</section>"""

def s_trust():
    # [VALIDAR] años, FSSC 22000 vigente a nombre de DMV y alcance Kosher/Halal (ver guía del Bloque 2)
    items = [('<span data-count="30">30</span><em>+</em>', "Años de experiencia técnica,<br>desde Deutsche Química"),
             ("FSSC <em>22000</em>", "Sistema de inocuidad<br>certificado"),
             ("Kosher<span class=\"dh-dot\"></span>Halal", "Certificaciones disponibles<br>por producto"),
             ("NOM<em>-</em>247", "Formulación conforme para<br>harinas de trigo y maíz")]
    cells = "".join(f'<div class="dh-stat" data-r style="--d:{i*.08:.2f}s"><p class="dh-display dh-stat-n">{n}</p><p>{t}</p></div>'
                    for i, (n, t) in enumerate(items))
    return f'<section class="dh dh-trust" id="respaldo" aria-label="Respaldo"><div class="dh-wrap dh-trust-grid">{cells}</div></section>'

WHY = [("Formulación a la medida", "Cada premezcla se diseña para tu producto, tu dosis de adición y tu equipo de mezclado. Sin fórmulas genéricas que obligan a ajustar el proceso."),
       ("Cumplimiento normativo", "Diseñamos con la regulación como requisito de origen: NOM-247-SSA1-2008, etiquetado y declaraciones nutrimentales de tu producto final."),
       ("Control lote por lote", "Certificado de análisis por lote, trazabilidad de materias primas y retención de muestras."),
       ("Acompañamiento en planta", "Capacitación a tu personal de producción y calidad, revisión de puntos de adición y seguimiento después de la primera producción.")]

def s_why():
    items = "".join(f'<article class="dh-why-item" data-r style="--d:{i*.1:.1f}s"><span class="dh-idx">0{i+1}</span><h3>{t}</h3><p>{d}</p></article>'
                    for i, (t, d) in enumerate(WHY))
    return f"""<section class="dh dh-sec dh-why" id="por-que-dmv"><div class="dh-wrap">
<div class="dh-why-top">
 <h2 class="dh-display dh-h2" data-words>Un socio técnico que responde por el resultado en tu línea</h2>
 <p class="dh-lead" data-r>Un ingrediente correcto puede fallar si se dosifica mal, se mezcla de forma desigual o no se adapta a tu proceso. Por eso no solo entregamos una premezcla: entendemos tu especificación, formulamos contigo, controlamos cada lote y acompañamos a tu equipo hasta que el resultado es consistente.</p>
</div>
<div class="dh-why-body">{photo("dmv-inicio-por-que.jpg", "Especialista de DMV Premixes revisando una formulación en laboratorio", "Laboratorio / formulación")}<div class="dh-why-grid">{items}</div></div>
</div></section>"""

STEPS = [("Diagnóstico", "Revisamos tu especificación, norma aplicable, proceso, punto de adición y problemas actuales."),
         ("Formulación", "Proponemos la fórmula, el vehículo y la presentación. Enviamos ficha técnica y muestra para evaluación."),
         ("Producción y control", "Fabricamos con control de pesaje, mezclado y análisis por lote. Cada entrega incluye su certificado."),
         ("Acompañamiento", "Capacitamos a tu equipo y damos seguimiento a resultados para ajustar lo necesario.")]

def s_method():
    steps = "".join(f'<li class="dh-step"><span class="dh-step-n">0{i+1} / 04</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(STEPS))
    return f"""<section class="dh dh-sec dh-method dh-inset" id="como-trabajamos"><div class="dh-wrap dh-method-grid">
<div class="dh-method-side">
 <h2 class="dh-display dh-h2" data-r>Del requerimiento técnico al lote conforme</h2>
 <p class="dh-lead" data-r>Un método de cuatro pasos para que la fórmula funcione en tu línea, no solo en el papel.</p>
 <div data-r>{btn("Conocer el proceso de desarrollo", "/desarrollo-a-la-medida/", "dark-ghost")}</div>
</div>
<div class="dh-steps"><span class="dh-rail" aria-hidden="true"><i></i></span><ol>{steps}</ol></div>
</div></section>"""

SOLS = [("Premezclas nutricionales", "Vitaminas, minerales y aminoácidos combinados en una sola adición homogénea y dosificable.", "premezclas-nutricionales"),
        ("Fortificación de harinas", "Premezclas para cumplir la NOM-247-SSA1-2008 en harinas de trigo y maíz, con control de homogeneidad.", "fortificacion-de-harinas"),
        ("Enzimas y mejorantes", "Desempeño de masa, volumen, tolerancia y vida de anaquel en panificación.", "enzimas-y-mejorantes"),
        ("The Fermenters", "Nuestra nueva línea de enzimas para harinas, enfocada en fermentación y comportamiento de la masa.", "the-fermenters"),
        ("Aditivos e ingredientes funcionales", "Ingredientes seleccionados por su función en tu aplicación: textura, estabilidad, conservación.", "aditivos-e-ingredientes-funcionales"),
        ("Desinfección y tratamiento de agua", "Soluciones para agua de proceso y sanitización como parte de tu programa de inocuidad.", "desinfeccion-y-tratamiento-de-agua")]

def s_port():
    rows = "".join(f'<a class="dh-sol" href="/soluciones/{u}/" data-r style="--d:{i*.05:.2f}s"><span class="dh-sol-n">0{i+1}</span>'
                   f'<span class="dh-sol-t">{t}</span><span class="dh-sol-d">{d}</span><span class="dh-sol-a">{ARROW}</span></a>'
                   for i, (t, d, u) in enumerate(SOLS))
    return f"""<section class="dh dh-sec dh-port" id="soluciones"><div class="dh-wrap">
<div class="dh-port-head"><h2 class="dh-display dh-h2" data-r>Lo que resolvemos en tu proceso</h2>
<p class="dh-lead" data-r>Organizamos nuestro portafolio por la necesidad que atiende, no solo por el ingrediente.</p></div>
<nav class="dh-sols" aria-label="Soluciones">{rows}</nav>
<div class="dh-port-more" data-r><p>Nueve líneas de solución, un mismo estándar técnico.</p>{btn("Ver todas las soluciones", "/soluciones/", "line")}</div>
</div></section>"""

INDS = [("Molinos de trigo y maíz", "Cumplimiento de fortificación, homogeneidad en harina y dosificadores estables.", "molinos", "rgba(246,247,242,.9)"),
        ("Panificación industrial", "Consistencia de masa ante variaciones de harina, volumen y frescura.", "panificacion", "#195DE4"),
        ("Alimentos procesados", "Fortificación y funcionalidad sin afectar sabor, color ni proceso.", "alimentos", "#195DE4"),
        ("Bebidas", "Vitaminas y minerales estables y de fácil dispersión en bebidas listas, polvos y concentrados.", "bebidas", "#F6F7F2"),
        ("Nutrición animal", "Premezclas vitamínicas y minerales para alimento balanceado de aves, cerdos, rumiantes y mascotas.", "nutricion-animal", "#8798B2")]

def s_ind():
    cards = "".join(
        f'<article class="dh-card" style="--i:{i}"><div class="dh-card-in dh-c{i+1}">'
        f'<div class="dh-card-txt"><div class="dh-card-top"><span></span><span>0{i+1} / 05</span></div>'
        f'<h3>{t}</h3><p>{d}</p><a class="dh-link" href="/industrias/{u}/"><span class="dh-arw">{ARROW}</span>Ver la industria</a></div>'
        f'<div class="dh-card-art">{photo(f"dmv-industria-{u}.jpg", t, t)}</div></div></article>'
        for i, (t, d, u, col) in enumerate(INDS))
    return f"""<section class="dh dh-sec dh-ind dh-inset" id="industrias"><div class="dh-wrap">
<div class="dh-ind-head"><h2 class="dh-display dh-h2" data-r>Conocemos los retos de tu sector</h2>
<p class="dh-lead" data-r>Un molino, una panificadora y una planta de alimento balanceado tienen problemas distintos. Trabajamos con conocimiento específico de cada proceso.</p></div>
<div class="dh-cards">{cards}</div>
</div></section>"""

CARE = ["Capacitación en planta para producción y calidad",
        "Soporte para auditorías de clientes y de certificación",
        "Documentación técnica completa: ficha técnica, hoja de seguridad, certificado de análisis",
        "Atención de desviaciones con análisis de causa y plan de acción"]

def s_care():
    lis = "".join(f'<li data-r style="--d:{i*.08:.2f}s"><span>{ARROW}</span>{t}</li>' for i, t in enumerate(CARE))
    return f"""<section class="dh dh-sec dh-care" id="acompanamiento"><div class="dh-wrap">
<div class="dh-care-grid">
 <div><h2 class="dh-display dh-h2" data-r>Más que ingredientes: acompañamiento en tu proceso</h2>
 <p class="dh-lead" data-r>Nos aseguramos de que cada solución se use correctamente. Capacitamos a tus operadores y a tu equipo de calidad, revisamos contigo el punto de adición y damos seguimiento a los resultados analíticos.</p>
 <div data-r>{btn("Solicitar una visita técnica", CONTACTO, "blue")}</div></div>
 <ul class="dh-care-list">{lis}</ul>
</div></div></section>"""

def s_quote():
    return f"""<section class="dh dh-sec dh-quote" aria-label="Mensaje de la Dirección"><div class="dh-wrap">
<figure class="dh-quote-card" data-r><div class="dh-quote-photo"><div class="dh-img dh-quote-art" aria-hidden="true">{symbol_svg("dh-sym-quote", "rgba(246,247,242,.75)")}</div></div><div class="dh-quote-body"><span class="dh-quote-mark" aria-hidden="true">“</span>
<blockquote><p data-words>Construimos relaciones de largo plazo, acompañando a nuestros clientes en la selección, aplicación y seguimiento de las soluciones que forman parte de sus procesos.</p></blockquote>
<figcaption class="dh-quote-foot"><span class="dh-avatar">JP<img src="{UPLOADS}Gemini_Generated_Image_ack0spack0spack0.jpeg" alt="Juan Pablo Maya" loading="lazy" onerror="this.remove()"></span>
<span class="dh-who"><b>Juan Pablo Maya</b><span>Director General, DMV Premixes</span></span><svg class="dh-sig" viewBox="0 0 120 40" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M6 28c6-14 12-22 14-18s-6 22-2 22 10-16 14-16-2 14 2 14 8-10 12-10 0 8 4 8 10-14 16-14-4 16 2 16 14-10 20-12 10 2 16-2"/><path d="M40 34c20-3 44-4 70-6"/></svg></figcaption></div></figure>
</div></div></section>"""

def s_close():
    return f"""<div class="dh dh-close-wrap"><section class="dh-close dh-inset" id="contacto-inicio"><div class="dh-close-art" aria-hidden="true">{symbol_svg("dh-sym-close", "rgba(246,247,242,.55)")}</div><div class="dh-wrap">
<h2 class="dh-display dh-h2" data-r>¿Tienes un reto de formulación o de cumplimiento?</h2>
<p class="dh-lead" data-r>Cuéntanos qué producto fabricas y qué necesitas lograr. Un especialista técnico revisará tu caso y te propondrá el siguiente paso.</p>
<div class="dh-btns" data-r>{btn("Iniciar un proyecto", CONTACTO, "light")}{btn("Escribir por WhatsApp", WHATSAPP, "wa", WA_ICON, ext=True)}</div>
</div></section></div>"""

def s_frase():
    return """<section class="dh dh-sec dh-frase" aria-label="Nosotros"><div class="dh-wrap">
<p class="dh-display dh-frase-t" data-words>En <span style="color:#1C1B17">DMV Premixes</span> combinamos conocimiento técnico, experiencia y atención cercana para desarrollar premezclas e ingredientes.</p>
</div></section>"""

SECTIONS = [("1 · Hero", s_hero), ("2 · Franja de confianza", s_trust), ("3 · Por qué DMV", s_why),
            ("4 · Cómo trabajamos", s_method), ("5 · Soluciones", s_port), ("6 · Industrias", s_ind),
            ("7 · Acompañamiento técnico", s_care), ("8 · Mensaje de la Dirección", s_quote)]

def minify_css(s):
    s = re.sub(r"/\*.*?\*/", "", s, flags=re.S)
    s = re.sub(r"\s*\n\s*", "", s)
    return s.strip()

def assets():
    js = JS.replace("__SYMBOL__", json.dumps(SYMBOL))
    return ("<!-- DMV Premixes · Inicio: estilos y animaciones de toda la página. No borrar. -->\n"
            f"<style>{minify_css(CSS)}</style>\n<script>{JS_EARLY}</script>\n<script>{js}</script>")

# ------------------------------------------------------------------ ELEMENTOR
_n = 0
def rid(seed):
    global _n; _n += 1
    return hashlib.md5(f"inicio-{seed}-{_n}".encode()).hexdigest()[:7]

def html_widget(title, html):
    return {"id": rid(title), "elType": "widget", "widgetType": "html", "isInner": False, "elements": [],
            "settings": {"_title": title, "html": html}}

def con(title, widgets):
    zero = {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}
    return {"id": rid(title), "elType": "container", "isInner": False, "elements": widgets,
            "settings": {"_title": title, "content_width": "full", "flex_direction": "column",
                         "flex_gap": {"column": "0", "row": "0", "isLinked": True, "unit": "px", "size": 0},
                         "padding": zero, "padding_tablet": zero, "padding_mobile": zero, "margin": zero}}

def elementor_json():
    content = []
    for i, (title, fn) in enumerate(SECTIONS):
        ws = [html_widget(title, fn())]
        if i == 0:
            ws.insert(0, html_widget("Estilos y animaciones (no borrar)", assets()))
        content.append(con(title, ws))
    tpl = {"content": content, "page_settings": {"hide_title": "yes"}, "version": "0.4",
           "title": "Inicio 2026 (DMV)", "type": "page"}
    out = ROOT / "elementor/plantillas/12-inicio.json"
    out.write_text(json.dumps(tpl, ensure_ascii=False, indent=2))
    print("OK", out.relative_to(ROOT))

# ------------------------------------------------------------------ VISTA PREVIA
def preview():
    font = base64.b64encode((ROOT / "brand/fonts/Rinter-Regular.woff2").read_bytes()).decode()
    logo = "".join(f'<path d="{d}"/>' for d in LOGO_PATHS)
    chev = '<svg viewBox="0 0 12 8"><path d="M1 1.5 6 6.5 11 1.5"/></svg>'
    wa = WA_ICON
    head = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DMV Premixes · Nuevo Inicio (vista previa)</title>
<meta name="claude:search" content="Vista previa del nuevo Inicio de un sitio de premezclas nutricionales. Hero azul con partículas que forman un símbolo, franja de respaldo, método en cuatro pasos, lista de soluciones, tarjetas apiladas de industrias y cierre comercial. Página corporativa moderna con animaciones al hacer scroll.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@100;400;700&display=swap" rel="stylesheet">
<style>@font-face{{font-family:Rinter;src:url(data:font/woff2;base64,{font}) format("woff2");font-display:swap;}}
html,body{{margin:0;background:#F6F7F2;}}
.mock-h{{position:fixed;z-index:50;top:16px;left:16px;right:16px;display:flex;justify-content:space-between;pointer-events:none;}}
.mock-h>div{{pointer-events:auto;display:flex;align-items:center;gap:28px;height:64px;padding:0 24px;border-radius:20px;background:rgba(246,247,242,.12);border:1px solid rgba(246,247,242,.22);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);color:#F6F7F2;font:400 14px Archivo,sans-serif;transition:background .4s;}}
body.sc .mock-h>div{{background:rgba(28,27,23,.84);border-color:rgba(246,247,242,.12);}}
.mock-h svg{{height:24px;width:auto;fill:#F6F7F2;}}
.mock-h a{{color:inherit;text-decoration:none;}}
.mock-h .nav a{{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 14px;margin:0 4px;border:1px solid transparent;border-radius:999px;}}
.mock-h .nav a:hover{{border-color:#F6F7F2;background:rgba(246,247,242,.1);}}
.mock-h .nav svg{{height:9px;width:auto;fill:none;stroke:#F6F7F2;stroke-width:2;}}
.mock-h .r{{gap:10px;padding:0 8px;}}
.mock-h .ic{{width:48px;height:48px;border-radius:50%;display:grid;place-items:center;background:rgba(25,93,228,.5);}}
.mock-h .ic.wa{{background:#25D366;}}
.mock-h .ic svg{{height:22px;fill:#F6F7F2;stroke:none;}}
.mock-h .cta{{height:48px;display:inline-flex;align-items:center;padding:0 26px;border:1px solid #F6F7F2;border-radius:999px;}}
.mock-f{{background:#1C1B17;color:#8798B2;font:400 14px Archivo,sans-serif;padding:80px 24px;text-align:center;}}
@media(max-width:1199px){{.mock-h .nav{{display:none;}}}}
@media(max-width:767px){{.mock-h{{top:10px;left:10px;right:10px;}}.mock-h>div{{height:56px;padding:0 16px;}}.mock-h .r{{display:none;}}}}
</style></head><body>
<header class="mock-h"><div><svg viewBox="0 0 1049.08 207.64">{logo}</svg><span class="nav"><a href="#">Soluciones {chev}</a><a href="#">Industrias {chev}</a><a href="#">Desarrollo a la Medida</a><a href="#">Calidad</a><a href="#">Nosotros</a></span></div>
<div class="r"><span class="ic wa">{wa}</span><span class="ic"><svg viewBox="0 0 24 24"><path d="M7 18a2 2 0 1 0 0 4 2 2 0 0 0 0-4Zm10 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4ZM1 2v2h2l3.6 7.6L5.2 14c-.6 1.2.3 2.5 1.6 2.5H19v-2H7.4l1.1-2h7.4c.8 0 1.4-.4 1.7-1l3.6-6.5H5.2L4.3 2H1Z"/></svg></span><a class="cta" href="#">Iniciar un proyecto</a></div></header>
<script>addEventListener('scroll',function(){{document.body.classList.toggle('sc',scrollY>40)}},{{passive:true}});</script>
"""
    body = assets() + "\n" + "\n".join(fn() for _, fn in SECTIONS)
    # Fotos ya disponibles: se incrustan en la vista previa (el visor no carga imágenes externas)
    import io
    try:
        from PIL import Image
        fotos = pathlib.Path("/mnt/project-files/dmv-premixes/fotos")
        for f in sorted(fotos.glob("*.jpg")) if fotos.exists() else []:
            im = Image.open(f); im.thumbnail((700, 900)); buf = io.BytesIO(); im.save(buf, "JPEG", quality=72)
            body = body.replace(UPLOADS + f.name, "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode())
    except ImportError:
        pass
    foot = '\n<footer class="mock-f">Footer actual del sitio (newsletter, enlaces y datos de contacto)</footer></body></html>'
    out = ROOT / "prototipo/inicio-v2.html"
    out.write_text(head + body + foot)
    print("OK", out.relative_to(ROOT))

if __name__ == "__main__":
    elementor_json()
    preview()
