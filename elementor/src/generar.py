"""Genera las plantillas de Elementor (JSON importables) en elementor/plantillas/.

Uso:  python3 elementor/src/generar.py
"""
import json, re, hashlib, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "elementor/plantillas"

# Paleta autorizada
RB, SG, CS, TG, CB, WS = "#195DE4", "#E9E6DF", "#8798B2", "#5A5154", "#1C1B17", "#F6F7F2"
MAPS = "https://www.google.com/maps/search/?api=1&query=Nicol%C3%A1s+San+Juan+165+Del+Valle+Benito+Ju%C3%A1rez+CDMX"
WA_GREEN = "#25D366"          # excepción aprobada: botón de WhatsApp
WHATSAPP = "https://wa.me/525543577104"
LOGO_WHITE = "https://dmvpremixes.com/wp-content/uploads/Asset-6DMV_LOGO_PRIMARY_WHITE-1024x203.png"

_n = 0
def rid(seed):
    """IDs estables (mismo resultado en cada generación)."""
    global _n; _n += 1
    return hashlib.md5(f"{seed}-{_n}".encode()).hexdigest()[:7]

def px(v, u="px"): return {"unit": u, "size": v, "sizes": []}
def box(t, r, b, l, u="px"):
    return {"unit": u, "top": str(t), "right": str(r), "bottom": str(b), "left": str(l), "isLinked": False}
def radius(v): return {"unit": "px", "top": str(v), "right": str(v), "bottom": str(v), "left": str(v), "isLinked": True}
def typo(prefix, fam, size, size_m=None, lh=None, ls=None):
    d = {f"{prefix}_typography": "custom", f"{prefix}_font_family": fam,
         f"{prefix}_font_weight": "400", f"{prefix}_font_size": px(size)}
    if size_m: d[f"{prefix}_font_size_mobile"] = px(size_m)
    if lh: d[f"{prefix}_line_height"] = px(lh, "em")
    if ls is not None: d[f"{prefix}_letter_spacing"] = px(ls)
    return d

def widget(kind, settings): return {"id": rid(kind), "elType": "widget", "widgetType": kind, "settings": settings, "elements": [], "isInner": False}
def container(settings, elements, inner=False):
    return {"id": rid("con"), "elType": "container", "isInner": inner, "settings": settings, "elements": elements}

# Botones: Archivo 14 / 400, igual que el menú del header (decisión del cliente).
# (Si algún día vuelven a Rinter: compensar 0.143em con +2px arriba / -2px abajo.)

def button(text, url, *, outline_white=False, size=15, pad=(14, 40), extra=None):
    d = 0
    s = {"text": text, "link": {"url": url, "is_external": "", "nofollow": "", "custom_attributes": ""},
         "button_text_color": WS, "background_color": RB,
         "button_background_background": "classic", "button_background_color": RB,
         "border_radius": radius(999), "text_padding": box(pad[0] + d, pad[1], pad[0] - d, pad[1])}
    if outline_white:
        s.update({"hover_color": RB, "button_background_hover_background": "classic", "button_background_hover_color": WS,
                  "border_border": "solid", "border_width": radius(1), "border_color": WS})
    else:
        s.update({"hover_color": WS, "button_background_hover_background": "classic", "button_background_hover_color": "#1450C6"})
    s.update(typo("typography", "Archivo", 14))
    if extra: s.update(extra)
    return widget("button", s)

def save(name, title, kind, content):
    OUT.mkdir(parents=True, exist_ok=True)
    tpl = {"content": content, "page_settings": {}, "version": "0.4", "title": title, "type": kind}
    (OUT / name).write_text(json.dumps(tpl, ensure_ascii=False, indent=2))
    print("OK", name)

# ------------------------------------------------------------------ HERO
MARQUEE_CSS = """<style>
.dmv-marquee{position:relative;width:100vw;margin:110px 0 0 calc(50% - 50vw);overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);}
.dmv-marquee-track{display:flex;width:max-content;animation:dmv-marquee 32s linear infinite;}
.dmv-marquee:hover .dmv-marquee-track{animation-play-state:paused;}
.dmv-marquee-item{flex:none;width:250px;display:flex;align-items:center;justify-content:center;color:#F6F7F2;opacity:.82;transition:opacity .2s;}
.dmv-marquee-item:hover{opacity:1;}
.dmv-marquee-item svg{height:46px;width:auto;max-width:200px;}
@keyframes dmv-marquee{to{transform:translateX(-50%);}}
@media (prefers-reduced-motion:reduce){.dmv-marquee-track{animation:none;}}
@media (max-width:767px){.dmv-marquee{margin-top:72px;}.dmv-marquee-item{width:200px;}.dmv-marquee-item svg{height:38px;}}
</style>"""

def marquee_html():
    """Franja animada con logos de clientes. Hoy: marcas FICTICIAS de ejemplo (brand/clientes-ejemplo)."""
    logos = sorted((ROOT / "brand/clientes-ejemplo").glob("*.svg"))
    def items(hidden):
        out = []
        for f in logos:
            svg = re.sub(r'\s(xmlns|role|aria-label)="[^"]*"', "", f.read_text().strip())
            label = f.stem.replace("-", " ").title()
            svg = svg.replace("<svg", '<svg aria-hidden="true"' if hidden else f'<svg role="img" aria-label="{label}"', 1)
            out.append(f'<div class="dmv-marquee-item">{svg}</div>')
        return "\n".join(out)
    return (MARQUEE_CSS + "\n<!-- Logos de clientes: marcas de EJEMPLO. Reemplazar por los logos reales. -->\n"
            '<div class="dmv-marquee" aria-label="Clientes"><div class="dmv-marquee-track">\n'
            + items(False) + "\n<!-- copia para el desplazamiento continuo -->\n" + items(True) + "\n</div></div>")

def hero():
    return [container({
        "_title": "Hero",
        "content_width": "boxed", "boxed_width": px(1120),
        "flex_direction": "column", "flex_justify_content": "center", "flex_align_items": "center",
        "flex_gap": {"column": "0", "row": "0", "isLinked": True, "unit": "px", "size": 0},
        "padding": box(170, 24, 64, 24), "padding_mobile": box(130, 16, 56, 16),
        "overflow": "hidden",
        "background_background": "classic", "background_color": RB,
        "background_overlay_background": "gradient",
        "background_overlay_color": "rgba(28,27,23,0.28)", "background_overlay_color_stop": px(0, "%"),
        "background_overlay_color_b": "rgba(246,247,242,0.24)", "background_overlay_color_b_stop": px(100, "%"),
        "background_overlay_gradient_type": "linear", "background_overlay_gradient_angle": px(180, "deg"),
        "background_overlay_opacity": px(1),
    }, [
        widget("image", {
            "image": {"url": LOGO_WHITE, "id": "", "alt": "DMV Premixes", "source": "library", "size": ""},
            "image_size": "full", "align": "center", "width": px(500), "width_mobile": px(80, "%"),
            "_margin": box(0, 0, 48, 0)}),
        widget("heading", {"title": "Precisión en cada formulación", "header_size": "h1", "align": "center",
                           "title_color": WS, **typo("typography", "Rinter", 64, 36, 1.12, -1)}),
        widget("text-editor", {
            "editor": "<p>DMV Premixes es una marca especializada en el desarrollo y suministro de premezclas nutricionales personalizadas para las industrias de alimentos, bebidas y nutrición animal.</p>",
            "align": "center", "text_color": WS,
            "_element_width": "initial", "_element_custom_width": px(800), "_element_custom_width_mobile": px(100, "%"),
            "_margin": box(22, 0, 40, 0), **typo("typography", "Archivo", 18, 16, 1.6)}),
        container({
            "_title": "Botones", "content_width": "full", "width": px(100, "%"),
            "flex_direction": "row", "flex_direction_mobile": "column",
            "flex_justify_content": "center", "flex_align_items": "center", "flex_align_items_mobile": "stretch",
            "flex_gap": {"column": "20", "row": "14", "isLinked": False, "unit": "px", "size": 20},
            "padding": box(0, 0, 0, 0)},
            [button("Ver Soluciones", "#soluciones", outline_white=True, extra={"align_mobile": "justify"}),
             button("Consulta una asesoría", "#contacto", outline_white=True, extra={"align_mobile": "justify"})],
            inner=True),
        widget("html", {"_title": "Franja de logos de clientes", "_element_width": "inherit", "html": marquee_html()}),
    ])]

# ------------------------------------------------------------------ HEADER
def brand_html():
    svg = (ROOT / "brand/logos/dmv-logo-primary-white.svg").read_text()
    paths = re.findall(r'<path class="cls-1" d="([^"]+)"', svg)
    full = "".join(f'<path d="{d}"/>' for d in paths)
    mark = "".join(f'<path d="{d}"/>' for d in paths[:3])
    return (
        '<a href="/" class="dmv-brand" aria-label="DMV Premixes — Inicio">'
        f'<svg class="dmv-logo-full" viewBox="0 0 1049.08 207.64" fill="{WS}" aria-hidden="true">{full}</svg>'
        f'<span class="dmv-mark"><svg viewBox="0 0 248.1 207.64" fill="{WS}" aria-hidden="true">{mark}</svg></span>'
        '</a>\n'
        '<script>(function(){function u(){document.body.classList.toggle("dmv-scrolled",window.scrollY>40)}'
        'window.addEventListener("scroll",u,{passive:true});u();})();</script>')

HEADER_CSS_OUTER = """/* Header flotante: dos barras (izquierda logo + menú · derecha acciones) */
selector{position:fixed;top:0;left:0;right:0;z-index:999;pointer-events:none;}
body.admin-bar selector{top:32px;}
@media (max-width:782px){body.admin-bar selector{top:46px;}}"""

GLASS_CSS = """/* Vidrio claro arriba; vidrio Carbon Black al hacer scroll */
selector{pointer-events:auto;--width:auto;width:auto;flex:0 0 auto;-webkit-backdrop-filter:blur(18px) saturate(1.4);backdrop-filter:blur(18px) saturate(1.4);transition:background-color .3s,border-color .3s;}
body.dmv-scrolled selector{background-color:rgba(28,27,23,.84) !important;border-color:rgba(246,247,242,.12) !important;}"""

LEFT_CSS = GLASS_CSS + """

/* Logo completo arriba, solo el símbolo al hacer scroll */
selector .dmv-brand{position:relative;display:block;height:40px;width:158px;transition:width .35s ease;}
selector .dmv-logo-full{pointer-events:none;position:absolute;left:12px;top:50%;width:142px;height:auto;transform:translateY(-50%);transition:opacity .25s,transform .35s;}
selector .dmv-mark{position:absolute;left:0;top:0;width:40px;height:40px;border-radius:50%;background:#195DE4;display:grid;place-items:center;opacity:0;transform:scale(.6);transition:opacity .25s,transform .35s;}
selector .dmv-mark svg{width:20px;height:auto;}
body.dmv-scrolled selector .dmv-brand{width:40px;}
body.dmv-scrolled selector .dmv-logo-full{opacity:0;transform:translateY(-50%) scale(.92);}
body.dmv-scrolled selector .dmv-mark{opacity:1;transform:none;}
@media (max-width:767px){selector .dmv-brand{width:140px;}selector .dmv-logo-full{width:124px;}}

/* Menú: texto blanco; hover encerrado en una píldora con borde White Sand (como "Contáctanos") */
selector .elementor-nav-menu--main .elementor-item{height:40px;display:flex;align-items:center;padding-top:0;padding-bottom:0;border:1px solid transparent;border-radius:999px;transition:border-color .2s,background-color .2s;}
selector .elementor-nav-menu--main .elementor-item:hover,
selector .elementor-nav-menu--main .elementor-item:focus,
selector .elementor-nav-menu--main .elementor-item.highlighted{border-color:#F6F7F2;background-color:rgba(246,247,242,.10);color:#F6F7F2;}
selector .elementor-nav-menu--dropdown{min-width:220px;border-radius:12px;overflow:hidden;box-shadow:0 20px 48px rgba(28,27,23,.12);}
selector .elementor-nav-menu--dropdown a{white-space:nowrap;}

/* Pantallas muy chicas (iPhone SE, Android compactos): solo el símbolo, para que quepa el carrito */
@media (max-width:374px){
  selector .dmv-brand{width:40px;}
  selector .dmv-logo-full{opacity:0;}
  selector .dmv-mark{opacity:1;transform:none;}
}

/* Menú desplegable (celular y ⋮ en computadora) con el estilo del header */
selector .elementor-nav-menu__container.elementor-nav-menu--dropdown{top:calc(100% + 10px);border-radius:24px;padding:8px;background:#FFFFFF;box-shadow:0 2px 4px rgba(28,27,23,.06),0 24px 56px rgba(28,27,23,.18);}
selector .elementor-nav-menu--dropdown li + li{border-top:1px solid #E9E6DF;}
selector .elementor-nav-menu--dropdown a.elementor-item{padding:14px 18px !important;font-size:17px !important;line-height:1.3;color:#1C1B17 !important;border-radius:14px;background:transparent;}
selector .elementor-nav-menu--dropdown a.elementor-item:hover,
selector .elementor-nav-menu--dropdown a.elementor-item:focus,
selector .elementor-nav-menu--dropdown a.elementor-item.elementor-item-active{background:rgba(25,93,228,.08) !important;color:#195DE4 !important;}
selector .elementor-nav-menu--dropdown .sub-arrow{color:#8798B2;}


/* Botón ⋮ / hamburguesa: círculo perfecto de 40px */
selector .elementor-menu-toggle{width:40px;height:40px;padding:0;margin:0;border:0;border-radius:50%;background-color:rgba(246,247,242,.12);align-items:center;justify-content:center;box-sizing:border-box;}
/* Solo se muestra en celular, o en escritorio al hacer scroll (regla de abajo); arriba en escritorio queda oculto */
@media (min-width:768px){selector .elementor-menu-toggle{display:none;}}
@media (max-width:767px){selector .elementor-menu-toggle{display:flex;}}
selector .elementor-menu-toggle:hover,selector .elementor-menu-toggle.elementor-active{background-color:rgba(25,93,228,.5);}
selector .elementor-menu-toggle svg{width:20px;height:20px;}
selector .elementor-menu-toggle i{font-size:20px;}

/* Panel del menú: debajo de la barra, alineado a su borde izquierdo */
selector .elementor-widget-nav-menu,selector .elementor-widget-nav-menu .elementor-widget-container{position:static;}
selector .elementor-nav-menu__container.elementor-nav-menu--dropdown{position:absolute;top:calc(100% + 8px);left:0;min-width:280px;z-index:20;}
@media (max-width:767px){selector .elementor-nav-menu__container.elementor-nav-menu--dropdown{width:calc(100vw - 32px);}}

/* Al hacer scroll (escritorio): se ocultan los enlaces y aparece el botón ⋮ (referencia Butter) */
@media (min-width:768px){
  body.dmv-scrolled selector .elementor-nav-menu--main{display:none;}
  body.dmv-scrolled selector .elementor-menu-toggle{display:flex;}
  body.dmv-scrolled selector .elementor-nav-menu--dropdown{display:block;}
  body.dmv-scrolled selector .elementor-menu-toggle:not(.elementor-active) .elementor-menu-toggle__icon--open{display:none;}
  body.dmv-scrolled selector .elementor-menu-toggle:not(.elementor-active)::before{content:"";display:block;width:20px;height:20px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%23F6F7F2'%3E%3Ccircle cx='12' cy='5' r='1.8'/%3E%3Ccircle cx='12' cy='12' r='1.8'/%3E%3Ccircle cx='12' cy='19' r='1.8'/%3E%3C/svg%3E") center/contain no-repeat;}
}"""

RIGHT_CSS = GLASS_CSS + """

/* Botón Contáctanos: borde blanco arriba, sin borde al hacer scroll */
selector .elementor-icon-wrapper{display:flex;line-height:0;}
selector .elementor-icon{width:40px;height:40px;padding:0;display:flex;align-items:center;justify-content:center;font-size:20px;}
selector .elementor-icon svg{width:20px;height:20px;}
/* Botón Contáctanos: Archivo 14, alto 40px */
selector .elementor-button{height:40px;padding:0 22px;display:inline-flex;align-items:center;box-sizing:border-box;border:1px solid #F6F7F2;}
body.dmv-scrolled selector .elementor-button{border-color:transparent;}

/* Contáctanos: mismo hover que el menú (píldora con borde White Sand y fondo blanco suave) */
selector .elementor-button{transition:border-color .2s,background-color .2s,color .2s;}
selector .elementor-button:hover,
selector .elementor-button:focus{background-color:rgba(246,247,242,.10) !important;border-color:#F6F7F2 !important;color:#F6F7F2 !important;}"""

def glass(title, pad, css, elements):
    return container({
        "_title": title,
        "content_width": "full",
        "flex_direction": "row", "flex_justify_content": "flex-start", "flex_align_items": "center",
        "flex_wrap": "nowrap",
        "flex_gap": {"column": "12", "row": "8", "isLinked": False, "unit": "px", "size": 12},
        "padding": pad,
        "background_background": "classic", "background_color": "rgba(246,247,242,0.14)",
        "border_border": "solid", "border_width": radius(1), "border_color": "rgba(246,247,242,0.35)",
        "border_radius": radius(999),
        "box_shadow_box_shadow_type": "yes",
        "box_shadow_box_shadow": {"horizontal": 0, "vertical": 8, "blur": 30, "spread": 0, "color": "rgba(28,27,23,0.10)"},
        "custom_css": css,
    }, elements, inner=True)

def header():
    left = glass("Barra izquierda: logo + menú", box(6, 6, 6, 6), LEFT_CSS, [
        widget("html", {"_title": "Logo DMV (completo / símbolo)", "html": brand_html()}),
        widget("nav-menu", {
            "_title": "Menú",
            "menu": "",                       # elegir tu menú en el panel
            "layout": "horizontal", "align_items": "center", "pointer": "none",
            "submenu_icon": {"value": "fas fa-chevron-down", "library": "fa-solid"},
            "dropdown": "mobile", "toggle": "burger", "toggle_align": "right", "full_width": "",
            **typo("menu_typography", "Archivo", 14),
            "color_menu_item": WS, "color_menu_item_hover": WS, "color_menu_item_active": WS,
            "padding_horizontal_menu_item": px(14), "padding_vertical_menu_item": px(0),
            "menu_space_between": px(2),
            "color_dropdown_item": CB, "background_color_dropdown_item": "#FFFFFF",
            "color_dropdown_item_hover": CB, "background_color_dropdown_item_hover": "rgba(25,93,228,0.12)",
            **typo("dropdown_typography", "Archivo", 14),
            "toggle_color": WS, "toggle_color_hover": WS,
            "toggle_background_color": "rgba(246,247,242,0.12)", "toggle_background_color_hover": "rgba(25,93,228,0.5)",
            "toggle_border_width": px(0), "toggle_border_radius": px(999), "toggle_size": px(20),
        }),
    ])
    right = glass("Barra derecha: WhatsApp + Contáctanos", box(6, 6, 6, 6), RIGHT_CSS, [
        widget("icon", {
            "_title": "WhatsApp",
            "selected_icon": {"value": "fab fa-whatsapp", "library": "fa-brands"},
            "view": "stacked", "shape": "circle",
            "primary_color": WA_GREEN, "secondary_color": "#FFFFFF",
            "hover_primary_color": TG, "hover_secondary_color": "#FFFFFF",
            "size": px(20), "icon_padding": px(10),
            "link": {"url": WHATSAPP, "is_external": "on", "nofollow": "", "custom_attributes": ""},
        }),
        widget("icon", {
            "_title": "Carrito (tienda)",
            "selected_icon": {"value": "fas fa-shopping-cart", "library": "fa-solid"},
            "view": "stacked", "shape": "circle",
            "primary_color": CS, "secondary_color": WS,
            "hover_primary_color": TG, "hover_secondary_color": WS,
            "size": px(20), "icon_padding": px(10),
            "link": {"url": "#", "is_external": "", "nofollow": "", "custom_attributes": "aria-label|Tienda"},
        }),
        button("Contáctanos", "/contactanos/", size=14, pad=(11, 20), extra={"hide_mobile": "hidden-mobile"}),
    ])
    return [container({
        "_title": "Header (fijo)",
        "content_width": "boxed", "boxed_width": px(1120),
        "flex_direction": "row", "flex_justify_content": "space-between", "flex_align_items": "center",
        "flex_wrap": "nowrap",
        "flex_gap": {"column": "12", "row": "12", "isLinked": True, "unit": "px", "size": 12},
        "padding": box(16, 24, 0, 24), "padding_mobile": box(16, 16, 0, 16),
        "custom_css": HEADER_CSS_OUTER,
    }, [left, right])]

# ------------------------------------------------------------------ FOOTER
def heading4(text):
    return widget("heading", {"title": text, "header_size": "h4", "title_color": WS,
                              "_margin": box(0, 0, 18, 0), **typo("typography", "Rinter", 17, None, 1.2)})

def link_list(items):
    return widget("icon-list", {
        "view": "traditional",
        "icon_list": [{"_id": rid("li"), "text": text,
                       "selected_icon": {"value": "", "library": ""},
                       "link": {"url": url, "is_external": "on" if url.startswith("http") else "", "nofollow": "", "custom_attributes": ""}}
                      for text, url in items],
        "space_between": px(10), "text_color": SG, "text_color_hover": "#FFFFFF",
        "custom_css": "selector .elementor-icon-list-text{overflow-wrap:anywhere;}",
        **typo("icon_typography", "Archivo", 14, None, 1.5),
    })

FORM_CSS = """selector .elementor-field-group .elementor-field{height:46px;padding:0 18px;border-radius:999px;}
selector .elementor-field::placeholder{color:#8798B2;opacity:1;}
selector .elementor-field:focus{border-color:#F6F7F2 !important;box-shadow:none;}
selector .elementor-message{color:#F6F7F2;font-size:14px;}"""

def footer():
    newsletter = container({
        "_title": "Newsletter", "content_width": "full",
        "width": px(46, "%"), "width_mobile": px(100, "%"),
        "flex_direction": "column", "flex_gap": {"column": "0", "row": "0", "isLinked": True, "unit": "px", "size": 0},
        "padding": box(0, 0, 0, 0)}, [
        heading4("Suscríbete a nuestro Newsletter"),
        widget("text-editor", {"editor": "<p>Recibe novedades, artículos técnicos y lanzamientos de DMV Premixes.</p>",
                               "text_color": SG, "_element_width": "initial", "_element_custom_width": px(380),
                               "_element_custom_width_mobile": px(100, "%"),
                               **typo("typography", "Archivo", 14, None, 1.6)}),
        widget("form", {
            "_title": "Formulario newsletter",
            "form_name": "Newsletter",
            "form_fields": [{"_id": rid("f"), "custom_id": "email", "field_type": "email",
                             "field_label": "Correo", "placeholder": "Escribe tu correo",
                             "required": "true", "width": "100"}],
            "show_labels": "", "button_text": "Suscríbete", "button_width": "", "button_align": "start",
            "success_message": "¡Gracias! Te suscribiste correctamente.",
            "column_gap": px(0), "row_gap": px(14),
            "field_text_color": WS, "field_background_color": "rgba(0,0,0,0)",
            "field_border_color": CS, "field_border_width": radius(1), "field_border_radius": radius(999),
            **typo("field_typography", "Archivo", 14),
            "button_background_color": RB, "button_text_color": WS,
            "button_background_hover_color": "#1450C6", "button_hover_color": WS,
            "button_border_radius": radius(999),
            "button_text_padding": box(11, 22, 11, 22),
            **typo("button_typography", "Archivo", 14),
            "_element_width": "initial", "_element_custom_width": px(380), "_element_custom_width_mobile": px(100, "%"),
            "_margin": box(26, 0, 0, 0),
            "custom_css": FORM_CSS,
        }),
    ], inner=True)
    explora = container({
        "_title": "Explora", "content_width": "full", "width": px(20, "%"), "width_mobile": px(40, "%"),
        "flex_direction": "column", "padding": box(0, 0, 0, 0)}, [
        heading4("Explora"),
        link_list([("Soluciones", "/soluciones/"), ("Industrias", "/industrias/"),
                   ("Desarrollo a la medida", "/desarrollo-a-la-medida/"), ("Calidad e inocuidad", "/calidad/"),
                   ("Nosotros", "/nosotros/"), ("Contacto", "/contactanos/"),
                   ("Aviso de Privacidad", "/aviso-de-privacidad/"), ("Ubicación", MAPS)]),
    ], inner=True)
    contacto = container({
        "_title": "Contacto", "content_width": "full", "width": px(26, "%"), "width_mobile": px(52, "%"),
        "flex_direction": "column", "padding": box(0, 0, 0, 0)}, [
        heading4("Contacto"),
        link_list([("contacto@dmvpremixes.com", "mailto:contacto@dmvpremixes.com"),
                   ("WhatsApp +52 55 4357 7104", WHATSAPP),
                   ("Iniciar un proyecto", "/contactanos/#formulario")]),
    ], inner=True)
    top = container({
        "_title": "Columnas", "content_width": "full", "width": px(100, "%"),
        "flex_direction": "row", "flex_wrap": "nowrap", "flex_wrap_mobile": "wrap",
        "flex_justify_content": "space-between", "flex_align_items": "flex-start",
        "flex_gap": {"column": "40", "row": "40", "isLinked": True, "unit": "px", "size": 40},
        "flex_gap_mobile": {"column": "24", "row": "40", "isLinked": False, "unit": "px", "size": 24},
        "padding": box(0, 0, 0, 0)}, [newsletter, explora, contacto], inner=True)
    bottom = container({
        "_title": "Logo y derechos", "content_width": "full", "width": px(100, "%"),
        "flex_direction": "row", "flex_direction_mobile": "column",
        "flex_justify_content": "flex-start", "flex_align_items": "center", "flex_align_items_mobile": "flex-start",
        "flex_gap": {"column": "40", "row": "20", "isLinked": False, "unit": "px", "size": 40},
        "margin": box(64, 0, 0, 0), "padding": box(0, 0, 0, 0)}, [
        container({"_title": "Logo", "content_width": "full", "width": px(46, "%"), "width_mobile": px(100, "%"),
                   "padding": box(0, 0, 0, 0)}, [
            widget("image", {"image": {"url": LOGO_WHITE, "id": "", "alt": "DMV Premixes", "source": "library", "size": ""},
                             "image_size": "full", "align": "left", "width": px(160)})], inner=True),
        widget("text-editor", {"editor": "<p>© 2026 DMV Premixes. Todos los derechos reservados.</p>",
                               "text_color": CS, **typo("typography", "Archivo", 13, None, 1.5)}),
    ], inner=True)
    # Envoltura White Sand: el espacio arriba del footer y sus esquinas redondeadas no muestran el fondo del sitio
    return [container({
        "_title": "Footer (envoltura)",
        "content_width": "full", "flex_direction": "column",
        "padding": box(72, 0, 0, 0), "padding_mobile": box(56, 0, 0, 0),
        "background_background": "classic", "background_color": WS,
    }, [container({
        "_title": "Footer",
        "content_width": "boxed", "boxed_width": px(1120), "width": px(100, "%"),
        "flex_direction": "column",
        "flex_gap": {"column": "0", "row": "0", "isLinked": True, "unit": "px", "size": 0},
        "padding": box(72, 24, 36, 24), "padding_mobile": box(56, 16, 32, 16),
        "background_background": "classic", "background_color": CB,
        "border_radius": {"unit": "px", "top": "28", "right": "28", "bottom": "0", "left": "0", "isLinked": False},
    }, [top, bottom], inner=True)])]

# ------------------------------------------------------------------ SECCIONES DE INICIO
def eyebrow(text):
    """Etiqueta de sección con línea superior (como en la estructura del cliente)."""
    return widget("heading", {
        "_title": f"Etiqueta: {text}", "title": text, "header_size": "div", "title_color": RB,
        **typo("typography", "Archivo", 13, None, 1.4),
        "_element_width": "inherit",
        "_border_border": "solid", "_border_width": box(1, 0, 0, 0), "_border_color": "rgba(25,93,228,0.28)",
        "_padding": box(14, 0, 0, 0), "_margin": box(0, 0, 48, 0), "_margin_mobile": box(0, 0, 32, 0)})

def section(title, anchor, elements, extra=None):
    s = {"_title": title, "_element_id": anchor,
         "content_width": "boxed", "boxed_width": px(1120),
         "flex_direction": "column", "flex_align_items": "stretch",
         "flex_gap": {"column": "0", "row": "0", "isLinked": True, "unit": "px", "size": 0},
         "padding": box(72, 24, 72, 24), "padding_mobile": box(56, 16, 56, 16),
         "background_background": "classic", "background_color": WS}
    if extra: s.update(extra)
    return container(s, elements)

PILLARS = [("Conocimiento Técnico", "fas fa-layer-group"),
           ("Soluciones a la medida", "fas fa-sliders-h"),
           ("Capacitación Especializada", "fas fa-graduation-cap"),
           ("Atención Cercana", "fas fa-headset")]

def nosotros():
    pillars = [widget("icon-box", {
        "_title": f"Pilar: {name}",
        "selected_icon": {"value": icon, "library": "fa-solid"}, "position": "top",
        "title_text": name, "description_text": "", "title_size": "div",
        "primary_color": TG, "hover_primary_color": RB, "icon_size": px(28), "icon_space": px(14),
        "title_color": RB, **typo("title_typography", "Archivo", 15, 14, 1.35),
        "text_align": "center",
        "_element_width": "initial", "_element_custom_width": px(22, "%"), "_element_custom_width_mobile": px(46, "%"),
    }) for name, icon in PILLARS]
    return [section("Nosotros", "nosotros", [
        eyebrow("Nosotros"),
        widget("heading", {
            "_title": "Frase (efecto Color Swipe Reveal)",
            "title": 'En <span style="color:#1C1B17">DMV Premixes</span> combinamos conocimiento técnico, experiencia y atención cercana para desarrollar premezclas e ingredientes.',
            "header_size": "h2", "align": "center", "title_color": TG,
            **typo("typography", "Rinter", 48, 28, 1.25, -0.5),
            "typography_font_size_tablet": px(38),
            "_css_classes": "dmv-reveal",
            "_element_width": "initial", "_element_custom_width": px(1000), "_element_custom_width_mobile": px(100, "%"),
            "_flex_align_self": "center"}),
        container({
            "_title": "Pilares", "content_width": "full", "width": px(100, "%"),
            "flex_direction": "row", "flex_wrap": "wrap",
            "flex_justify_content": "center", "flex_align_items": "flex-start",
            "flex_gap": {"column": "24", "row": "32", "isLinked": False, "unit": "px", "size": 24},
            "flex_gap_mobile": {"column": "16", "row": "28", "isLinked": False, "unit": "px", "size": 16},
            "padding": box(0, 0, 0, 0), "margin": box(56, 0, 44, 0), "margin_mobile": box(40, 0, 36, 0),
            "custom_css": "selector{max-width:820px;align-self:center;}"}, pillars, inner=True),
        container({"_title": "Botón", "content_width": "full", "width": px(100, "%"),
                   "flex_direction": "row", "flex_justify_content": "center", "padding": box(0, 0, 0, 0)},
                  [button("Solicita una evaluación técnica", "/contactanos/")], inner=True),
    ])]

CARD_CSS = """/* Tarjeta: el botón siempre abajo, alineado entre tarjetas */
selector .elementor-widget-button{margin-top:auto;}
selector{transition:transform .25s,box-shadow .25s;}
selector:hover{transform:translateY(-4px);box-shadow:0 2px 4px rgba(28,27,23,.04),0 20px 48px rgba(28,27,23,.10);}"""

SOLUTIONS = [("01", "Premezclas y<br>Fortificación", "Vitaminas, minerales, aminoácidos y formulaciones personalizadas.", "Ver Premezclas"),
             ("02", "Enzimas y<br>Mejorantes", "Aplicaciones en harinas, panificación y procesos alimentarios.", "Ver Enzimas"),
             ("03", "Aditivos e<br>Ingredientes", "Ingredientes funcionales según la aplicación.", "Ver Ingredientes")]

def soluciones():
    cards = [container({
        "_title": f"Tarjeta {num}", "content_width": "full",
        "width": px(30, "%"), "width_mobile": px(100, "%"), "_flex_size": "grow",
        "flex_direction": "column", "flex_align_items": "flex-start",
        "flex_gap": {"column": "0", "row": "0", "isLinked": True, "unit": "px", "size": 0},
        "min_height": px(320), "min_height_mobile": px(260),
        "padding": box(24, 24, 24, 24),
        "background_background": "classic", "background_color": "#FFFFFF",
        "border_border": "solid", "border_width": radius(1), "border_color": SG, "border_radius": radius(18),
        "box_shadow_box_shadow_type": "yes",
        "box_shadow_box_shadow": {"horizontal": 0, "vertical": 8, "blur": 24, "spread": 0, "color": "rgba(28,27,23,0.06)"},
        "custom_css": CARD_CSS,
    }, [
        widget("heading", {"title": num, "header_size": "div", "title_color": CS, "_margin": box(0, 0, 22, 0),
                           **typo("typography", "Archivo", 12)}),
        widget("heading", {"title": title, "header_size": "h3", "title_color": RB, "_margin": box(0, 0, 10, 0),
                           **typo("typography", "Rinter", 21, 20, 1.2)}),
        widget("text-editor", {"editor": f"<p>{desc}</p>", "align": "left", "text_color": TG, "_margin": box(0, 0, 24, 0),
                               **typo("typography", "Archivo", 14, None, 1.5)}),
        button(btn, "/soluciones/", size=14, pad=(12, 26)),
    ], inner=True) for num, title, desc, btn in SOLUTIONS]
    return [section("Soluciones", "soluciones", [
        eyebrow("Soluciones"),
        container({
            "_title": "Encabezado", "content_width": "full", "width": px(100, "%"),
            "flex_direction": "row", "flex_direction_mobile": "column", "flex_align_items": "flex-start",
            "flex_gap": {"column": "40", "row": "16", "isLinked": False, "unit": "px", "size": 40},
            "padding": box(0, 0, 0, 0), "margin": box(0, 0, 48, 0), "margin_mobile": box(0, 0, 32, 0)}, [
            widget("heading", {"title": "Nuestro<br>portafolio", "header_size": "h2", "title_color": CB,
                               "_element_width": "initial", "_element_custom_width": px(40, "%"),
                               "_element_custom_width_mobile": px(100, "%"),
                               **typo("typography", "Rinter", 38, 30, 1.12, -0.5)}),
            widget("text-editor", {
                "editor": "<p>En DMV Premixes desarrollamos soluciones de premezclas personalizadas que combinan conocimiento técnico, calidad de ingredientes y precisión de formulación para responder a los requerimientos nutricionales y funcionales de nuestros clientes.</p>",
                "align": "left", "text_color": TG, "_flex_size": "grow",
                **typo("typography", "Archivo", 16, 15, 1.6)}),
        ], inner=True),
        container({
            "_title": "Tarjetas", "content_width": "full", "width": px(100, "%"),
            "flex_direction": "row", "flex_direction_mobile": "column",
            "flex_align_items": "stretch", "flex_wrap": "nowrap",
            "flex_gap": {"column": "22", "row": "18", "isLinked": False, "unit": "px", "size": 22},
            "padding": box(0, 0, 0, 0)}, cards, inner=True),
        container({"_title": "Botón", "content_width": "full", "width": px(100, "%"),
                   "flex_direction": "row", "flex_justify_content": "center",
                   "padding": box(0, 0, 0, 0), "margin": box(40, 0, 0, 0)},
                  [button("Habla con un especialista", "/contactanos/")], inner=True),
    ], extra={
        # Brillo azul suave detrás de las tarjetas (sin bandas: se desvanece a White Sand)
        "background_background": "gradient", "background_color": "rgba(25,93,228,0.14)",
        "background_color_stop": px(0, "%"), "background_color_b": WS, "background_color_b_stop": px(62, "%"),
        "background_gradient_type": "radial", "background_gradient_position": "center center",
    })]

# ------------------------------------------------------------------ PÁGINAS: AVISO DE PRIVACIDAD Y CONTACTO
TEXTOS = ROOT / "elementor/textos"

def page_header(label, h1, intro):
    return [eyebrow(label),
            widget("heading", {"title": h1, "header_size": "h1", "title_color": CB,
                               **typo("typography", "Rinter", 48, 34, 1.08, -0.5), "_margin": box(0, 0, 16, 0)}),
            widget("text-editor", {"editor": f"<p>{intro}</p>", "text_color": TG,
                                   "_element_width": "initial", "_element_custom_width": px(680),
                                   "_element_custom_width_mobile": px(100, "%"),
                                   **typo("typography", "Archivo", 17, 16, 1.6)})]

LEGAL_CSS = """selector h2{font-family:'Rinter',sans-serif;font-weight:400;font-size:24px;line-height:1.2;color:#1C1B17;margin:40px 0 12px;}
selector p, selector li{color:#5A5154;}
selector ul{padding-left:20px;margin:0 0 16px;}
selector li{margin-bottom:6px;}
selector a{color:#195DE4;text-decoration:underline;}
selector strong{color:#1C1B17;font-weight:600;}"""

def aviso():
    html = (TEXTOS / "aviso-de-privacidad.html").read_text()
    return [section("Aviso de Privacidad", "aviso", [
        *page_header("Legal", "Aviso de Privacidad",
                     "Cómo tratamos y protegemos los datos personales que nos compartes."),
        widget("text-editor", {"editor": html, "text_color": TG,
                               "_element_width": "initial", "_element_custom_width": px(760),
                               "_element_custom_width_mobile": px(100, "%"),
                               "_margin": box(32, 0, 0, 0),
                               **typo("typography", "Archivo", 16, 15, 1.7),
                               "custom_css": LEGAL_CSS}),
    ], extra={"padding": box(160, 24, 72, 24), "padding_mobile": box(130, 16, 56, 16)})]

def field(cid, ftype, label, *, req=False, width="100", width_m="100", placeholder="", options=None, **extra):
    f = {"_id": rid("f"), "custom_id": cid, "field_type": ftype, "field_label": label,
         "placeholder": placeholder, "required": "true" if req else "",
         "width": width, "width_mobile": width_m}
    if options: f["field_options"] = "\n".join(options)
    f.update(extra)
    return f

CONTACT_FORM_CSS = """selector .elementor-field-group .elementor-field:not(.elementor-select-wrapper),
selector .elementor-select-wrapper select{min-height:48px;padding:12px 18px;border-radius:14px;}
selector textarea.elementor-field{min-height:140px;}
selector .elementor-field::placeholder{color:#8798B2;opacity:1;}
selector .elementor-field:focus, selector select:focus{border-color:#195DE4 !important;box-shadow:0 0 0 3px rgba(25,93,228,.15);outline:none;}
selector .elementor-field-type-acceptance > .elementor-field-label{display:none !important;}
selector .elementor-field-type-acceptance .elementor-field-subgroup{display:block;}
selector .elementor-field-type-acceptance .elementor-field-option{display:flex !important;align-items:center;gap:10px;}
selector .elementor-field-type-acceptance .elementor-field-option input{margin:0 !important;flex:none;width:18px;height:18px;accent-color:#195DE4;}
selector .elementor-field-type-acceptance .elementor-field-option label{display:inline !important;font-size:14px;line-height:1.5;color:#5A5154;margin:0 !important;padding:0 !important;}
selector .elementor-field-group-privacidad .elementor-field-option label::after{content:" *";color:#195DE4;}
@media(min-width:768px){selector .elementor-field-group-privacidad, selector .elementor-field-group-boletin{width:auto !important;flex:0 0 auto !important;max-width:none;margin-right:28px;}}
selector .elementor-field-type-acceptance a{color:#195DE4;text-decoration:underline;}
selector .elementor-field-type-upload input{padding:10px 0;border:0;}
selector .elementor-message{font-size:15px;line-height:1.6;}
selector .elementor-message.elementor-message-success{color:#195DE4;}"""

def contacto():
    form = widget("form", {
        "_title": "Formulario de inicio de proyecto",
        "form_name": "Inicio de proyecto",
        "form_fields": [
            field("motivo", "select", "¿En qué podemos ayudarte?", req=True, options=[
                "Desarrollar una formulación", "Cumplir la NOM-247 en mi harina", "Resolver un problema técnico",
                "Cotizar un ingrediente", "Solicitar documentación", "Capacitación", "Otro"]),
            field("nombre", "text", "Nombre completo", req=True, width="50", placeholder="Tu nombre"),
            field("empresa", "text", "Empresa", req=True, width="50", placeholder="Nombre de tu empresa"),
            field("correo", "email", "Correo de trabajo", req=True, width="50", placeholder="nombre@empresa.com"),
            field("telefono", "tel", "Teléfono / WhatsApp", width="50", placeholder="+52"),
            field("puesto", "select", "Puesto", width="50", options=[
                "Selecciona", "Dirección", "Compras", "Calidad", "I+D", "Producción", "Otro"]),
            field("industria", "select", "Industria", req=True, width="50", options=[
                "Molino", "Panificación", "Alimentos", "Bebidas", "Nutrición animal", "Otra"]),
            field("ubicacion", "text", "Estado / País", placeholder="Ej. Jalisco, México"),
            field("necesidad", "textarea", "Describe tu necesidad", req=True, rows="5",
                  placeholder="Producto, objetivo, volumen aproximado y plazo"),
            field("archivo", "upload", "Adjuntar especificación o ficha (opcional, PDF o Excel, máx. 10 MB)",
                  file_sizes="10", file_types="pdf,xls,xlsx,csv"),
            field("privacidad", "acceptance", "Aviso de Privacidad", req=True,
                  acceptance_text='Acepto el <a href="/aviso-de-privacidad/" target="_blank">Aviso de Privacidad</a>.'),
            field("boletin", "acceptance", "Boletín",
                  acceptance_text="Deseo recibir el boletín técnico (opcional)."),
        ],
        "show_labels": "true", "mark_required": "true", "input_size": "md",
        "button_text": "Enviar solicitud", "button_width": "100", "button_align": "start",
        "submit_actions": ["email"],
        "email_to": "contacto@dmvpremixes.com",
        "email_subject": "Nueva solicitud desde el sitio: [field id=\"motivo\"] · [field id=\"empresa\"]",
        "email_content": "[all-fields]",
        "email_from": "contacto@dmvpremixes.com",
        "email_from_name": "Sitio DMV Premixes",
        "email_reply_to": "correo",
        "email_content_type": "html",
        "success_message": "Gracias, recibimos tu solicitud. Un especialista técnico la revisará y te contactará en un máximo de un día hábil. Si es urgente, escríbenos por WhatsApp al +52 55 4357 7104.",
        "error_message": "No pudimos enviar tu solicitud. Intenta de nuevo o escríbenos a contacto@dmvpremixes.com.",
        "required_field_message": "Este campo es obligatorio.",
        "invalid_message": "Revisa este dato.",
        "custom_messages": "yes",
        "column_gap": px(16), "row_gap": px(18),
        "label_spacing": px(8), "label_color": CB, **typo("label_typography", "Archivo", 14),
        "mark_required_color": RB,
        "field_text_color": CB, "field_background_color": "#FFFFFF",
        "field_border_color": "rgba(28,27,23,0.18)", "field_border_width": radius(1), "field_border_radius": radius(14),
        **typo("field_typography", "Archivo", 15),
        "button_background_color": RB, "button_text_color": WS,
        "button_background_hover_color": "#1450C6", "button_hover_color": WS,
        "button_border_radius": radius(999), "button_text_padding": box(15, 40, 15, 40),
        **typo("button_typography", "Archivo", 14),
        "custom_css": CONTACT_FORM_CSS,
    })
    channels = link_list([("contacto@dmvpremixes.com", "mailto:contacto@dmvpremixes.com"),
                          ("WhatsApp +52 55 4357 7104", WHATSAPP),
                          ("Nicolás San Juan 165, col. Del Valle, Benito Juárez, CDMX", MAPS)])
    channels["settings"].update({"text_color": TG, "text_color_hover": RB})
    side = container({
        "_title": "Otros canales", "content_width": "full",
        "width": px(32, "%"), "width_tablet": px(100, "%"), "width_mobile": px(100, "%"),
        "flex_direction": "column", "padding": box(32, 28, 32, 28), "padding_mobile": box(24, 20, 24, 20),
        "background_background": "classic", "background_color": SG, "border_radius": radius(24)}, [
        widget("heading", {"title": "Otros canales", "header_size": "h3", "title_color": CB,
                           "_margin": box(0, 0, 16, 0), **typo("typography", "Rinter", 22, None, 1.2)}),
        channels,
        widget("text-editor", {"editor": "<p>Si tu solicitud es urgente, escríbenos por WhatsApp.</p>",
                               "text_color": TG, "_margin": box(16, 0, 0, 0),
                               **typo("typography", "Archivo", 14, None, 1.6)}),
    ], inner=True)
    main = container({
        "_title": "Formulario", "_element_id": "formulario", "content_width": "full",
        "width": px(64, "%"), "width_tablet": px(100, "%"), "width_mobile": px(100, "%"),
        "flex_direction": "column", "padding": box(36, 36, 36, 36), "padding_mobile": box(24, 20, 24, 20),
        "background_background": "classic", "background_color": "#FFFFFF", "border_radius": radius(24),
        "border_border": "solid", "border_width": radius(1), "border_color": "rgba(28,27,23,0.08)"}, [
        widget("heading", {"title": "¿En qué podemos ayudarte?", "header_size": "h2", "title_color": CB,
                           "_margin": box(0, 0, 24, 0), **typo("typography", "Rinter", 28, 24, 1.15)}),
        form,
    ], inner=True)
    return [section("Contacto", "contacto", [
        *page_header("Contacto", "Cuéntanos tu proyecto",
                     "Un especialista técnico, no un centro de atención genérico, revisará tu solicitud y te contactará para entender tu proceso."),
        container({"_title": "Formulario y canales", "content_width": "full", "width": px(100, "%"),
                   "flex_direction": "row", "flex_direction_tablet": "column", "flex_align_items": "flex-start",
                   "flex_gap": {"column": "32", "row": "24", "isLinked": False, "unit": "px", "size": 32},
                   "padding": box(0, 0, 0, 0), "margin": box(48, 0, 0, 0), "margin_mobile": box(32, 0, 0, 0)},
                  [main, side], inner=True),
    ], extra={"padding": box(160, 24, 72, 24), "padding_mobile": box(130, 16, 56, 16)})]

# ------------------------------------------------------------------ BLOQUE 3: PÁGINAS INTERNAS
CTA_CONTACTO = "/contactanos/#formulario"

def h2(text, color=CB, align="left", mb=16):
    return widget("heading", {"title": text, "header_size": "h2", "title_color": color, "align": align,
                              "_margin": box(0, 0, mb, 0), **typo("typography", "Rinter", 36, 28, 1.15, -0.5)})

def para(html, color=TG, width=720, size=17):
    return widget("text-editor", {"editor": html if html.startswith("<") else f"<p>{html}</p>", "text_color": color,
                                  "_element_width": "initial", "_element_custom_width": px(width),
                                  "_element_custom_width_mobile": px(100, "%"),
                                  **typo("typography", "Archivo", size, 16, 1.65)})

def row(title, items, mt=40, gap=20):
    return container({"_title": title, "content_width": "full", "width": px(100, "%"),
                      "flex_direction": "row", "flex_wrap": "wrap", "flex_align_items": "stretch",
                      "flex_gap": {"column": str(gap), "row": str(gap), "isLinked": True, "unit": "px", "size": gap},
                      "padding": box(0, 0, 0, 0), "margin": box(mt, 0, 0, 0), "margin_mobile": box(32, 0, 0, 0)},
                     items, inner=True)

def card(title, text, *, num=None, cols=4, bg="#FFFFFF", dark=False):
    """Tarjeta de texto: número o nada arriba, título Rinter, texto Archivo."""
    w = {4: "calc(25% - 15px)", 3: "calc(33.333% - 14px)", 2: "calc(50% - 10px)", 5: "calc(20% - 16px)"}[cols]
    tc, pc = (WS, SG) if dark else (CB, TG)
    els = []
    if num:
        els.append(widget("heading", {"title": num, "header_size": "div", "title_color": RB if not dark else WS,
                                      "_margin": box(0, 0, 14, 0), **typo("typography", "Archivo", 14, None, 1.2)}))
    els += [widget("heading", {"title": title, "header_size": "h3", "title_color": tc,
                               "_margin": box(0, 0, 10, 0), **typo("typography", "Rinter", 21, 20, 1.2)}),
            widget("text-editor", {"editor": f"<p>{text}</p>", "text_color": pc,
                                   **typo("typography", "Archivo", 15, None, 1.6)})]
    return container({"_title": f"Tarjeta: {title}", "content_width": "full", "flex_direction": "column",
                      "custom_css": f"selector{{--width:{w};width:{w};flex:none;}}@media(max-width:1024px){{selector{{--width:calc(50% - 10px);width:calc(50% - 10px);}}}}@media(max-width:767px){{selector{{--width:100%;width:100%;}}}}",
                      "padding": box(28, 26, 28, 26), "padding_mobile": box(24, 20, 24, 20),
                      "background_background": "classic", "background_color": bg,
                      "border_radius": radius(20)}, els, inner=True)

def checklist(items, color=TG):
    return widget("icon-list", {
        "view": "traditional",
        "icon_list": [{"_id": rid("li"), "text": t, "selected_icon": {"value": "fas fa-check", "library": "fa-solid"},
                       "link": {"url": "", "is_external": "", "nofollow": "", "custom_attributes": ""}} for t in items],
        "space_between": px(14), "icon_color": RB, "icon_size": px(14), "text_indent": px(10), "text_color": color,
        **typo("icon_typography", "Archivo", 16, 15, 1.55),
        "_margin": box(24, 0, 0, 0)})

def buttons(*btns, mt=36, center=False):
    return container({"_title": "Botones", "content_width": "full", "width": px(100, "%"),
                      "flex_direction": "row", "flex_wrap": "wrap",
                      "flex_justify_content": "center" if center else "flex-start",
                      "flex_gap": {"column": "12", "row": "12", "isLinked": True, "unit": "px", "size": 12},
                      "padding": box(0, 0, 0, 0), "margin": box(mt, 0, 0, 0)}, list(btns), inner=True)

def ghost_button(text, url):
    return button(text, url, extra={"button_text_color": RB, "background_color": "rgba(0,0,0,0)",
                                    "button_background_color": "rgba(0,0,0,0)",
                                    "border_border": "solid", "border_width": radius(1), "border_color": RB,
                                    "hover_color": WS, "button_background_hover_color": RB})

def two_col(title, left, right, mt=0):
    col = lambda t, els, w: container({"_title": t, "content_width": "full", "flex_direction": "column",
                                       "width": px(w, "%"), "width_mobile": px(100, "%"), "padding": box(0, 0, 0, 0)},
                                      els, inner=True)
    return container({"_title": title, "content_width": "full", "width": px(100, "%"),
                      "flex_direction": "row", "flex_direction_mobile": "column",
                      "flex_gap": {"column": "56", "row": "24", "isLinked": False, "unit": "px", "size": 56},
                      "padding": box(0, 0, 0, 0), "margin": box(mt, 0, 0, 0)},
                     [col("Izquierda", left, 40), col("Derecha", right, 60)], inner=True)

def quote(text, who):
    return section("Mensaje de la Dirección", "mensaje", [
        widget("heading", {"title": f"«{text}»", "header_size": "div", "align": "center", "title_color": WS,
                           "_element_width": "initial", "_element_custom_width": px(880),
                           "_element_custom_width_mobile": px(100, "%"), "_flex_align_self": "center",
                           **typo("typography", "Rinter", 30, 22, 1.35, -0.3)}),
        widget("text-editor", {"editor": f"<p>{who}</p>", "align": "center", "text_color": SG,
                               "_margin": box(24, 0, 0, 0), **typo("typography", "Archivo", 15, None, 1.5)}),
    ], extra={"background_color": RB, "border_radius": radius(28), "margin": box(0, 24, 0, 24),
              "margin_mobile": box(0, 12, 0, 12), "padding": box(88, 40, 88, 40), "padding_mobile": box(56, 20, 56, 20)})

def closing(title, text, btns):
    return section("Cierre", "cierre", [
        widget("heading", {"title": title, "header_size": "h2", "align": "center", "title_color": CB,
                           "_margin": box(0, 0, 16, 0), **typo("typography", "Rinter", 36, 28, 1.15, -0.5)}),
        widget("text-editor", {"editor": f"<p>{text}</p>", "align": "center", "text_color": TG,
                               "_element_width": "initial", "_element_custom_width": px(640),
                               "_element_custom_width_mobile": px(100, "%"), "_flex_align_self": "center",
                               **typo("typography", "Archivo", 17, 16, 1.6)}),
        buttons(*btns, mt=32, center=True),
    ], extra={"background_color": SG, "border_radius": radius(28), "margin": box(72, 24, 0, 24),
              "margin_mobile": box(56, 12, 0, 12)})

HEAD = {"padding": box(160, 24, 72, 24), "padding_mobile": box(130, 16, 56, 16)}
BODY = lambda **k: {"padding": box(72, 24, 72, 24), "padding_mobile": box(56, 16, 56, 16), **k}

def pagina_nosotros():
    return [
        section("Encabezado", "inicio-nosotros", page_header(
            "Nosotros", "Una nueva marca con décadas de experiencia técnica",
            "DMV Premixes es la evolución de Deutsche Química: el mismo conocimiento técnico y las mismas relaciones de largo plazo, con una estructura más ágil y enfocada en premezclas e ingredientes para la industria."), extra=HEAD),
        section("Historia", "historia", [two_col("Historia",
            [h2("Nuestra historia")],
            [para("<p>Durante décadas, como Deutsche Química, acompañamos a molinos, panificadoras y fabricantes de alimentos de México en la fortificación y el mejoramiento de sus productos.</p><p>Hoy somos DMV Premixes. El cambio refleja una decisión clara: concentrar nuestra experiencia en lo que mejor hacemos —formular, producir y acompañar la aplicación de premezclas— y hacerlo con una organización más cercana y ágil.</p>", width=640)])],
            extra=BODY(padding=box(0, 24, 72, 24))),
        section("Qué nos define", "identidad", [h2("Qué nos define"), row("Identidad", [
            card("Propósito", "Que cada alimento que lleva nuestras premezclas cumpla lo que promete: en su etiqueta, en su norma y en su desempeño.", cols=3, bg=WS),
            card("Misión", "Diseñar, producir y acompañar la aplicación de premezclas e ingredientes funcionales precisos, para que nuestros clientes fabriquen productos conformes, consistentes y competitivos.", cols=3, bg=WS),
            card("Visión", "Ser el socio técnico de referencia en premezclas para la industria de alimentos y nutrición animal de México y Latinoamérica, reconocido por la precisión de sus formulaciones y la cercanía de su acompañamiento.", cols=3, bg=WS),
        ])], extra=BODY(background_color=SG, border_radius=radius(28), margin=box(0, 24, 0, 24), margin_mobile=box(0, 12, 0, 12))),
        section("Cómo pensamos", "filosofia", [two_col("Filosofía", [h2("Cómo pensamos")], [checklist([
            "<strong>Precisión antes que volumen:</strong> una fórmula se valida por su resultado en planta, no por su ficha técnica.",
            "<strong>Ciencia aplicada:</strong> cada recomendación se sustenta en datos, norma y pruebas.",
            "<strong>Transparencia técnica:</strong> si algo no funciona, lo decimos y lo corregimos.",
            "<strong>Relaciones de largo plazo:</strong> crecemos cuando nuestros clientes crecen."])])], extra=BODY()),
        section("Capacidades", "capacidades", [h2("Capacidades"), row("Capacidades", [
            card("Formulación", "Diseño de premezclas de vitaminas, minerales, aminoácidos y enzimas según especificación y norma.", num="01"),
            card("Producción controlada", "Pesaje, mezclado y envasado con control de proceso y trazabilidad por lote.", num="02"),
            card("Control de calidad", "Documentación por lote y verificación de cada producción antes de su entrega.", num="03"),
            card("Asistencia técnica", "Capacitación, visitas a planta, soporte en auditorías y atención de desviaciones.", num="04"),
        ])], extra=BODY(padding=box(0, 24, 72, 24))),
        section("Compromiso", "compromiso", [two_col("Compromiso", [h2("Lo que puedes esperar de nosotros")], [checklist([
            "Un asesor técnico asignado que conoce tu proceso.",
            "Documentación completa con cada producto y cada lote.",
            "Respuesta documentada a cualquier desviación: causa, acción y verificación.",
            "Confidencialidad de tus fórmulas y especificaciones."])])], extra=BODY(padding=box(0, 24, 72, 24))),
        quote("Construimos relaciones de largo plazo, acompañando a nuestros clientes en la selección, aplicación y seguimiento de las soluciones que forman parte de sus procesos.",
              "<strong style=\"color:#F6F7F2\">Juan Pablo Maya</strong> · Director General"),
        closing("Hacia dónde vamos",
                "Queremos que cada vez más fabricantes dejen de comprar ingredientes por separado y trabajen con un socio que asume la formulación, el control y el acompañamiento. Seguiremos invirtiendo en desarrollo de aplicaciones, nuevas líneas como The Fermenters y capacitación técnica para la industria.",
                [button("Conocer nuestras soluciones", "/soluciones/"), ghost_button("Hablar con nosotros", CTA_CONTACTO)]),
    ]

def pagina_desarrollo():
    steps = [("Conversación técnica", "Entendemos tu producto, tu norma, tu proceso y tu objetivo."),
             ("Propuesta de fórmula", "Te enviamos la propuesta técnica con ficha técnica preliminar."),
             ("Muestra y evaluación", "Recibes una muestra para pruebas en tu laboratorio o en tu línea."),
             ("Ajuste y aprobación", "Ajustamos según tus resultados y emitimos la especificación final."),
             ("Producción y seguimiento", "Producimos, entregamos con su documentación y damos seguimiento al arranque.")]
    return [
        section("Encabezado", "inicio-desarrollo", page_header(
            "Desarrollo a la medida", "Formulamos contigo, desde la especificación hasta el primer lote",
            "Si tu producto necesita una premezcla que no existe en un catálogo, este es nuestro proceso.") +
            [buttons(button("Iniciar un desarrollo", CTA_CONTACTO), mt=32)], extra=HEAD),
        section("Proceso", "proceso", [h2("Nuestro proceso", color=WS), row("Pasos", [
            card(t, d, num=f"0{i}", cols=5, bg="rgba(246,247,242,0.08)", dark=True) for i, (t, d) in enumerate(steps, 1)])],
            extra=BODY(background_color=CB, border_radius=radius(28), margin=box(0, 24, 0, 24), margin_mobile=box(0, 12, 0, 12))),
        section("Qué necesitamos", "informacion", [two_col("Información", [h2("Para empezar, ayúdanos con")], [
            checklist(["Producto y aplicación", "Nutrientes o función que buscas", "Norma o especificación de tu cliente",
                       "Dosis de adición deseada y equipo de mezclado", "Volumen estimado de consumo"]),
            para("Tus fórmulas y especificaciones se manejan con confidencialidad. Podemos firmar un acuerdo de confidencialidad antes de iniciar.", width=560, size=15)])],
            extra=BODY()),
        closing("¿Tienes un producto en mente?", "Cuéntanos qué fabricas y qué necesitas lograr. Un especialista técnico revisará tu caso y te propondrá el siguiente paso.",
                [button("Iniciar un desarrollo", CTA_CONTACTO), ghost_button("Escribir por WhatsApp", WHATSAPP)]),
    ]

def pagina_calidad():
    return [
        section("Encabezado", "inicio-calidad", page_header(
            "Calidad e inocuidad", "Control en cada etapa, evidencia en cada lote",
            "Tu producto lleva tu marca. Por eso controlamos cada etapa de nuestro proceso y te entregamos la evidencia para demostrarlo ante tus clientes y ante la autoridad."), extra=HEAD),
        section("Nuestro sistema", "sistema", [h2("Nuestro sistema"), row("Sistema", [
            card("Inocuidad", "Un sistema de gestión de inocuidad que ordena cada etapa: recepción, pesaje, mezclado, envasado y liberación.", bg=WS),
            card("Trazabilidad", "Cada lote se rastrea desde la materia prima hasta tu planta.", bg=WS),
            card("Control por lote", "Cada producción se verifica y se entrega con su documentación.", bg=WS),
            card("Proveedores homologados", "Materias primas de proveedores evaluados y aprobados.", bg=WS),
        ])], extra=BODY(background_color=SG, border_radius=radius(28), margin=box(0, 24, 0, 24), margin_mobile=box(0, 12, 0, 12))),
        section("Documentación", "documentacion", [two_col("Documentación", [h2("Documentación disponible")], [
            checklist(["Ficha técnica por producto", "Hoja de datos de seguridad en español", "Certificado de análisis por lote",
                       "Cartas de garantía y cuestionarios de proveedor para tus auditorías"]),
            buttons(button("Solicitar documentación", CTA_CONTACTO), mt=32)])], extra=BODY()),
        section("Marco regulatorio", "normas", [two_col("Normas", [h2("Diseñamos con la norma como punto de partida")], [
            para("Nuestras formulaciones para harinas consideran la NOM-247-SSA1-2008. En productos de desinfección, la comunicación de peligros se alinea a la NOM-018-STPS-2015. Te apoyamos con la información técnica que necesitas para tu etiquetado y tus auditorías.", width=640)])],
            extra=BODY(padding=box(0, 24, 72, 24))),
        section("Desviaciones", "desviaciones", [two_col("Desviaciones", [h2("Si algo sale mal, respondemos con método")], [
            para("Ante cualquier resultado fuera de especificación investigamos la causa raíz con tu equipo, definimos acciones correctivas y verificamos su eficacia. Todo queda documentado.", width=640)])],
            extra=BODY(padding=box(0, 24, 72, 24))),
        closing("¿Necesitas documentación para una auditoría?", "Pídenos fichas técnicas, hojas de seguridad, certificados de análisis o cuestionarios de proveedor.",
                [button("Solicitar documentación", CTA_CONTACTO), ghost_button("Escribir por WhatsApp", WHATSAPP)]),
    ]

# ------------------------------------------------------------------ BLOQUE 5: SOLUCIONES E INDUSTRIAS
import json as _json

def list_card(title, items, bg="#FFFFFF"):
    return container({"_title": f"Lista: {title}", "content_width": "full", "flex_direction": "column",
                      "custom_css": "selector{--width:calc(50% - 10px);width:calc(50% - 10px);flex:none;}@media(max-width:767px){selector{--width:100%;width:100%;}}",
                      "padding": box(32, 30, 32, 30), "padding_mobile": box(24, 20, 24, 20),
                      "background_background": "classic", "background_color": bg, "border_radius": radius(20)}, [
        widget("heading", {"title": title, "header_size": "h2", "title_color": CB, "_margin": box(0, 0, 4, 0),
                           **typo("typography", "Rinter", 26, 22, 1.2)}),
        checklist(items)], inner=True)

def link_card(title, text, url, cols=3):
    c = card(title, text, cols=cols, bg="#FFFFFF")
    c["elements"].append(widget("heading", {"title": f'<a href="{url}">Conocer más →</a>', "header_size": "div",
                                            "title_color": RB, "_margin": box(18, 0, 0, 0),
                                            "custom_css": "selector a{color:#195DE4;}selector a:hover{text-decoration:underline;}",
                                            **typo("typography", "Archivo", 14, None, 1.4)}))
    c["settings"]["custom_css"] += "selector{transition:box-shadow .25s;}selector:hover{box-shadow:0 20px 48px rgba(28,27,23,.10);}"
    return c

def pagina_detalle(pg):
    secs = pg["sections"]; last = secs[-1]; body = secs[:-1]
    out = [section("Encabezado", "encabezado", page_header(pg["eyebrow"], pg["h1"], pg["intro"]) +
                   [buttons(button(last["cta"][0], CTA_CONTACTO), mt=32)], extra=HEAD)]
    lists = [s for s in body if s["bullets"]]
    texts = [s for s in body if not s["bullets"] and s["text"]]
    # Listas en pares de tarjetas sobre fondo Sand Grey
    if lists:
        out.append(section("Detalle", "detalle", [row("Listas", [list_card(s["h2"], s["bullets"]) for s in lists], mt=0)],
                           extra=BODY(background_color=SG, border_radius=radius(28), margin=box(0, 24, 0, 24),
                                      margin_mobile=box(0, 12, 0, 12))))
    for s in texts:
        out.append(section(s["h2"], "proceso", [two_col(s["h2"], [h2(s["h2"])], [para(s["text"], width=640)])], extra=BODY()))
    out.append(closing(last["h2"], last["text"] or "Cuéntanos tu caso y un especialista técnico te propondrá el siguiente paso.",
                       [button(last["cta"][0], CTA_CONTACTO), ghost_button("Escribir por WhatsApp", WHATSAPP)]))
    return out

SOL_LINEAS = [("Premezclas nutricionales", "Una sola adición, homogénea y conforme a tu especificación.", "premezclas-nutricionales"),
              ("Fortificación de harinas", "Cumplimiento de la NOM-247-SSA1-2008 con control de homogeneidad.", "fortificacion-de-harinas"),
              ("Vitaminas y minerales", "Fuentes seleccionadas por estabilidad, biodisponibilidad y compatibilidad.", "vitaminas-y-minerales"),
              ("Aminoácidos", "Balance proteico en nutrición animal y fortificación de alimentos.", "aminoacidos"),
              ("Enzimas y mejorantes", "Desempeño de masa, volumen y vida de anaquel.", "enzimas-y-mejorantes"),
              ("The Fermenters", "Enzimas para harinas enfocadas en fermentación.", "the-fermenters"),
              ("Aditivos e ingredientes funcionales", "Ingredientes elegidos por su función en tu aplicación.", "aditivos-e-ingredientes-funcionales"),
              ("Desinfección y tratamiento de agua", "Agua de proceso y sanitización dentro de tu programa de inocuidad.", "desinfeccion-y-tratamiento-de-agua"),
              ("Capacitación técnica", "Formación para producción y calidad sobre uso correcto de ingredientes.", "capacitacion-tecnica")]
SOL_NECESIDAD = [("Cumplir la NOM-247 en mi harina", "fortificacion-de-harinas", "Fortificación de harinas"),
                 ("Agregar vitaminas y minerales a mi producto", "premezclas-nutricionales", "Premezclas nutricionales"),
                 ("Mejorar volumen, tolerancia o frescura del pan", "enzimas-y-mejorantes", "Enzimas y mejorantes"),
                 ("Ajustar textura, estabilidad o conservación", "aditivos-e-ingredientes-funcionales", "Aditivos e ingredientes funcionales"),
                 ("Formular alimento balanceado", "../industrias/nutricion-animal", "Nutrición animal"),
                 ("Controlar la calidad microbiológica del agua", "desinfeccion-y-tratamiento-de-agua", "Desinfección y tratamiento de agua")]
IND = [("Molinos de trigo y maíz", "Fortificación conforme a norma y harina consistente.", "molinos"),
       ("Panificación industrial", "Masa predecible, volumen y frescura.", "panificacion"),
       ("Alimentos procesados", "Fortificación y funcionalidad sin afectar el producto.", "alimentos"),
       ("Bebidas", "Nutrientes estables y fáciles de dispersar.", "bebidas"),
       ("Nutrición animal", "Premezclas a la medida por especie y etapa.", "nutricion-animal")]

def pagina_soluciones():
    nec = widget("icon-list", {
        "view": "traditional",
        "icon_list": [{"_id": rid("li"), "text": f"{q} <span style=\"color:#195DE4\">→ {a}</span>",
                       "selected_icon": {"value": "fas fa-arrow-right", "library": "fa-solid"},
                       "link": {"url": f"/soluciones/{u}/".replace("/soluciones/../", "/"), "is_external": "", "nofollow": "", "custom_attributes": ""}}
                      for q, u, a in SOL_NECESIDAD],
        "space_between": px(18), "icon_color": RB, "icon_size": px(13), "text_indent": px(12), "text_color": CB,
        "divider": "yes", "divider_color": "rgba(28,27,23,0.10)",
        **typo("icon_typography", "Archivo", 17, 15, 1.5), "_margin": box(8, 0, 0, 0)})
    return [
        section("Encabezado", "encabezado", page_header("Soluciones", "Premezclas e ingredientes funcionales para cada etapa de tu proceso",
                "Elige por lo que necesitas lograr: cumplir una norma, fortificar un producto, mejorar el desempeño de tu masa o asegurar la inocuidad de tu agua de proceso."), extra=HEAD),
        section("Por necesidad", "necesidad", [two_col("Necesidad", [h2("¿Qué necesitas resolver?")], [nec])], extra=BODY(padding=box(0, 24, 72, 24))),
        section("Líneas", "lineas", [h2("Líneas de solución"), row("Tarjetas", [link_card(t, d, f"/soluciones/{u}/") for t, d, u in SOL_LINEAS])],
                extra=BODY(background_color=SG, border_radius=radius(28), margin=box(0, 24, 0, 24), margin_mobile=box(0, 12, 0, 12))),
        closing("¿No encuentras exactamente lo que buscas?", "La mayoría de nuestros proyectos empieza con una necesidad que no está en un catálogo. Cuéntanos tu caso.",
                [button("Solicitar desarrollo a la medida", "/desarrollo-a-la-medida/"), ghost_button("Hablar con un especialista", CTA_CONTACTO)]),
    ]

def pagina_industrias():
    return [
        section("Encabezado", "encabezado", page_header("Industrias", "Soluciones pensadas para los retos de tu industria",
                "Un molino, una panificadora y una planta de alimento balanceado tienen problemas distintos. Por eso trabajamos con conocimiento específico de cada proceso."), extra=HEAD),
        section("Industrias", "industrias", [row("Tarjetas", [link_card(t, d, f"/industrias/{u}/") for t, d, u in IND], mt=0)],
                extra=BODY(background_color=SG, border_radius=radius(28), margin=box(0, 24, 0, 24), margin_mobile=box(0, 12, 0, 12))),
        closing("¿Tu industria no aparece aquí?", "Escríbenos: muchas de nuestras soluciones se adaptan a otras aplicaciones.",
                [button("Hablar con un especialista", CTA_CONTACTO), ghost_button("Escribir por WhatsApp", WHATSAPP)]),
    ]

def generar_soluciones_industrias():
    import zipfile
    pages = _json.loads((TEXTOS / "soluciones-industrias.json").read_text())
    out = OUT / "soluciones-industrias"; out.mkdir(parents=True, exist_ok=True)
    files = []
    def put(name, title, content):
        tpl = {"content": content, "page_settings": {}, "version": "0.4", "title": title, "type": "page"}
        (out / name).write_text(_json.dumps(tpl, ensure_ascii=False, indent=2)); files.append(name)
    put("20-soluciones.json", "DMV - Soluciones (general)", pagina_soluciones())
    put("30-industrias.json", "DMV - Industrias (general)", pagina_industrias())
    for i, pg in enumerate(pages):
        slug = pg["url"].strip("/").split("/")[-1]
        pre = "2" if pg["url"].startswith("/soluciones/") else "3"
        name = pg["eyebrow"].replace("Soluciones · ", "Solución - ").replace("Industrias · ", "Industria - ")
        put(f"{pre}{i:01d}-{slug}.json" if False else f"{pre}-{slug}.json", f"DMV - {name}", pagina_detalle(pg))
    with zipfile.ZipFile(OUT / "soluciones-industrias.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in files: z.write(out / f, f)
    print("OK soluciones-industrias.zip", len(files))

if __name__ == "__main__":
    save("01-hero.json", "DMV - Hero", "container", hero())
    save("02-header.json", "DMV - Header", "header", header())
    save("03-footer.json", "DMV - Footer", "footer", footer())
    save("04-nosotros.json", "DMV - Nosotros", "container", nosotros())
    save("05-soluciones.json", "DMV - Soluciones", "container", soluciones())
    save("07-contacto.json", "DMV - Contacto", "page", contacto())
    save("08-aviso-de-privacidad.json", "DMV - Aviso de Privacidad", "page", aviso())
    save("09-pagina-nosotros.json", "DMV - Página Nosotros", "page", pagina_nosotros())
    save("10-pagina-calidad.json", "DMV - Página Calidad e inocuidad", "page", pagina_calidad())
    save("11-pagina-desarrollo.json", "DMV - Página Desarrollo a la medida", "page", pagina_desarrollo())
    generar_soluciones_industrias()
    # Fragmento suelto: código de la franja de logos para pegar en un widget HTML
    frag = ROOT / "elementor/fragmentos"; frag.mkdir(parents=True, exist_ok=True)
    (frag / "franja-logos.html").write_text(marquee_html() + "\n")
    print("OK fragmentos/franja-logos.html")
