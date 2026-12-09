# Bloque 2 — Nuevo Inicio (versión aprobada)

Archivo: `12-inicio.json` (Archivos del proyecto → `dmv-premixes/plantillas/`).
Vista previa: `prototipo/inicio-v2.html`.

## Qué trae
1. **Hero**: fondo en movimiento tenue, símbolo DMV con partículas, H1 «Precisión en cada formulación», descripción, 2 botones y flecha de scroll.
2. **Franja**: 30+ años · FSSC 22000 · Kosher · Halal · NOM-247.
3. **Por qué DMV**: título, texto, foto y 4 diferenciadores.
4. **Cómo trabajamos** (oscuro): 4 pasos con línea de progreso.
5. **Soluciones**: lista de 6 líneas.
6. **Industrias**: 5 tarjetas apiladas con foto.
7. **Acompañamiento técnico**.
8. **Mensaje del Director**: panel azul con el símbolo DMV a la izquierda; cita, avatar de Juan Pablo Maya y firma a la derecha.

Header y footer: los del sitio, sin cambios.

## Instalación (10 min)
1. **Respaldo del Inicio actual:** Páginas → Inicio → *Editar con Elementor* → flecha junto a *Publicar* → **Guardar como plantilla** → «Inicio anterior (respaldo)».
2. Sal del editor. *Plantillas → Plantillas guardadas* → **Importar plantillas** → sube `12-inicio.json` → *Importar ahora*.
3. Abre Inicio con Elementor → ícono de capas (*Estructura/Navegador*) → selecciona las secciones actuales → clic derecho → **Eliminar**.
4. En el lienzo vacío: ícono de carpeta (*Añadir plantilla*) → pestaña **Mis plantillas** → «Inicio 2026 (DMV)» → **Insertar**. Si pregunta por los ajustes de la página, elige **No**.
5. Engrane (Ajustes de página): Diseño = **Elementor Ancho completo** y *Ocultar título* = Sí.
6. **Publicar/Actualizar.** Elementor → Herramientas → **Regenerar archivos y datos**. Revisa en una ventana de incógnito.

> No borres el widget «Estilos y animaciones (no borrar)» del primer contenedor: tiene el diseño de toda la página.

## Fotos (Medios → Añadir nuevo, con estos nombres EXACTOS)
Aparecen solas al subirlas. Mientras no existan, se ve un degradado azul con la etiqueta «Foto · …».

| Archivo | Dónde | Sugerencia |
|---|---|---|
| `dmv-inicio-por-que.jpg` | Por qué DMV (vertical 4:5) | laboratorio / formulación |
| `dmv-industria-molinos.jpg` | Industrias 01 | molino de harina, trigo |
| `dmv-industria-panificacion.jpg` | Industrias 02 | panificación industrial |
| `dmv-industria-alimentos.jpg` | Industrias 03 | planta de alimentos |
| `dmv-industria-bebidas.jpg` | Industrias 04 | línea de embotellado |
| `dmv-industria-nutricion-animal.jpg` | Industrias 05 | alimento balanceado / granja |
| `Gemini_Generated_Image_ack0spack0spack0.jpeg (ya subida)` | Avatar circular (cuadrada 600×600) | retrato de Juan Pablo |

JPG de 1600 px de ancho (avatar 600×600), calidad 75–80, menos de 350 KB. Si WordPress le agrega «-1» al nombre, ya existía uno igual: bórralo y vuelve a subir.

## Header (opcional, solo más aire en el hover)
Theme Builder → Header → barra izquierda (logo + menú) → Avanzado → CSS personalizado → agrega al final:

```
selector .elementor-nav-menu--main > ul > li{margin:0 2px;}
selector .elementor-nav-menu--main .elementor-item{padding-left:12px !important;padding-right:12px !important;}
```

## Editar textos
Cada sección es un contenedor con un widget **HTML**: abre el widget y cambia el texto entre etiquetas.

## Por validar
- 30+ años y «desde Deutsche Química».
- FSSC 22000 vigente a nombre de DMV Premixes.
- Kosher · Halal: alcance por producto.

## Regenerar
`python3 elementor/src/inicio.py`
