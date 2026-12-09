"""Tienda DMV — datos de productos, vista previa y CSV para WooCommerce.

Uso:  python3 tienda/generar.py
Genera:
  prototipo/tienda.html                (vista previa autocontenida)
  tienda/productos-woocommerce.csv     (WooCommerce → Productos → Importar)
"""
import base64, csv, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "elementor/src"))
import inicio  # reutiliza logo, símbolo, flecha e ícono de WhatsApp

ENVIO_FIJO = 250.00          # [DEFINIR] tarifa fija de envío, MXN con IVA
CONTACTO = "https://dmvpremixes.com/contactanos/#formulario"

# Precios con IVA incluido, tomados de la tienda actual de Deutsche Química.
PRODUCTOS = [
    dict(sku="ALFAMALTO", name="Alfa amilasa maltogénica", short="Alfa amilasa", act="1,500 U/g", price=1436.80,
         dose="30–60 g / 100 kg", dmid=45, tags=["Vida de anaquel"],
         short_desc="Mantiene la miga suave por más tiempo en pan de caja, hamburguesa y tortilla.",
         desc="Prolonga la vida de anaquel en pan de caja, pan de hamburguesa, medias noches y tortilla. Puede alcanzar hasta 21 días de suavidad.",
         app="Pan de caja, pan de hamburguesa, medias noches y tortilla de harina",
         bg="#195DE4", pk=["#0F3FA6", "#2E6FF0", "#F6F7F2"]),
    dict(sku="ALFAFUNGAL", name="Alfa amilasa fungal", short="Alfa amilasa", act="5,000 U/g", price=949.60,
         dose="6–12 g / 100 kg", dmid=9, tags=["Volumen"],
         short_desc="Más volumen de pan y un color de miga más uniforme.",
         desc="Aumenta el volumen del pan y mejora el color de la miga. Corrige harinas con baja actividad amilásica.",
         app="Pan blanco, pan dulce y bollería",
         bg="#8798B2", pk=["#1C1B17", "#3A3833", "#F6F7F2"]),
    dict(sku="GLUCOSA", name="Glucosa oxidasa", short="Glucosa oxidasa", act="625 U/g", price=1054.00,
         dose="6–12 g / 100 kg", dmid=9, tags=["Fuerza de gluten", "Volumen"],
         short_desc="Fortalece el gluten sin resecar la miga. Sustituye ADA y ácido ascórbico.",
         desc="Fortalece el gluten y aumenta el volumen del pan sin resecar la miga. Es un sustituto de la azodicarbonamida y del ácido ascórbico.",
         app="Panificación industrial y harinas que requieren mayor fuerza",
         bg="#E9E6DF", pk=["#195DE4", "#4A82F0", "#F6F7F2"]),
    dict(sku="LIPASA", name="Lipasa fungal", short="Lipasa fungal", act="20,000 U/g", price=1318.48,
         dose="5–10 g / 100 kg", dmid=8, tags=["Volumen", "Vida de anaquel"],
         short_desc="Acondiciona el gluten y retiene la humedad de la corteza.",
         desc="Acondiciona el gluten y da mayor volumen al pan. Retarda la evaporación de humedad alrededor de la corteza, lo que prolonga la vida útil. Mejora la calidad de todo tipo de harina.",
         app="Todo tipo de harina de trigo y pan con corteza",
         bg="#1C1B17", pk=["#8798B2", "#A9B6CA", "#1C1B17"]),
    dict(sku="XILA", name="Xilanasa fungal", short="Xilanasa", act="6,500 U/g", price=949.60,
         dose="8–10 g / 100 kg", dmid=9, tags=["Absorción de agua", "Volumen"],
         short_desc="Mejor absorción de agua, masa más extensible y más volumen.",
         desc="Mejora la estabilidad y la absorción de agua de la masa. Aumenta la extensibilidad y el volumen del pan, y mejora la vida de anaquel.",
         app="Pan integral, harinas con alto contenido de fibra y masas congeladas",
         bg="#5A5154", pk=["#E9E6DF", "#F6F7F2", "#1C1B17"]),
]
for p in PRODUCTOS:
    p["dose_long"] = p["dose"].replace(" / 100 kg", " por cada 100 kg de harina de trigo")

ICON = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I_TRUCK = ICON('<path d="M3 7h11v9H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="17" r="1.8"/><circle cx="17" cy="17" r="1.8"/>')
I_DOC = ICON('<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>')
I_LOCK = ICON('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>')
I_FLASK = ICON('<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/><path d="M7 15h10"/>')
CHECK = ICON('<path d="M5 12.5 10 17 19 7"/>')
X = ICON('<path d="M6 6l12 12M18 6 6 18"/>')


def preview():
    t = (ROOT / "tienda/tienda.template.html").read_text()
    font = base64.b64encode((ROOT / "brand/fonts/Rinter-Regular.woff2").read_bytes()).decode()
    sym = "".join(f'<path d="{d}"/>' for d in inicio.SYMBOL)
    rep = {
        "__FONT__": font, "__LOGO__": "".join(f'<path d="{d}"/>' for d in inicio.LOGO_PATHS),
        "__WA__": inicio.WA_ICON, "__ARROW__": inicio.ARROW, "__CHECK__": CHECK, "__X__": X,
        "__I_TRUCK__": I_TRUCK, "__I_DOC__": I_DOC, "__I_LOCK__": I_LOCK, "__I_FLASK__": I_FLASK,
        "__PRODUCTS__": json.dumps(PRODUCTOS, ensure_ascii=False), "__SHIP__": str(ENVIO_FIJO),
        "__CONTACT__": CONTACTO, "__SYM__": json.dumps(sym),
    }
    for k, v in rep.items():
        t = t.replace(k, v)
    left = re.findall(r"__[A-Z_]+__", t)
    assert not left, left
    out = ROOT / "prototipo/tienda.html"
    out.write_text(t)
    print("OK", out.relative_to(ROOT))


def csv_woo():
    out = ROOT / "tienda/productos-woocommerce.csv"
    cols = ["Type", "SKU", "Name", "Published", "Is featured?", "Visibility in catalog", "Short description",
            "Description", "Tax status", "Tax class", "In stock?", "Stock", "Weight (kg)", "Regular price",
            "Categories", "Tags", "Attribute 1 name", "Attribute 1 value(s)", "Attribute 1 visible", "Attribute 1 global",
            "Attribute 2 name", "Attribute 2 value(s)", "Attribute 2 visible", "Attribute 2 global",
            "Attribute 3 name", "Attribute 3 value(s)", "Attribute 3 visible", "Attribute 3 global",
            "Meta: _dmv_dosis_media"]
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for p in PRODUCTOS:
            desc = f"<p>{p['desc']}</p><p><strong>Aplicación:</strong> {p['app']}.</p>"
            w.writerow(["simple", p["sku"], p["name"], 1, 0, "visible", p["short_desc"], desc, "taxable", "",
                        1, "", 1, f"{p['price']:.2f}", "Enzimas > Panificación", ", ".join(p["tags"]),
                        "Actividad", p["act"], 1, 0, "Dosis sugerida", p["dose_long"], 1, 0,
                        "Presentación", "Bolsa de 1 kg", 1, 0, p["dmid"]])
    print("OK", out.relative_to(ROOT))


if __name__ == "__main__":
    preview()
    csv_woo()
