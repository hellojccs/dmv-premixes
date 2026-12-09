# Bloque 2 — Nuevo Inicio

Archivo: `elementor/plantillas/12-inicio.json` (también en Archivos del proyecto → `dmv-premixes/plantillas/12-inicio.json`).
Vista previa con animaciones: `prototipo/inicio-v2.html`.

## Qué trae (orden del informe, cap. 8)
1. **Hero** con la estética original (azul con degradado, centrado). El logo se forma con partículas; se agrega «Premezclas nutricionales y funcionales a la medida» y «Scroll» con parallax.
2. **Franja de confianza** (sustituye la franja de logos de ejemplo): 30+ años · FSSC 22000 · Kosher/Halal · NOM-247.
3. **Por qué DMV**: el título se revela palabra por palabra (Color Swipe Reveal) + 4 diferenciadores.
4. **Cómo trabajamos**: 4 pasos con línea de progreso al hacer scroll.
5. **Soluciones**: lista de 6 líneas con relleno Royal Blue al pasar el cursor.
6. **Industrias**: 5 tarjetas apiladas con el símbolo DMV.
7. **Acompañamiento técnico**.
8. **Mensaje de la Dirección** (cita con revelado).
9. **Cierre comercial**: Iniciar un proyecto + WhatsApp.

El newsletter ya está en el footer, por eso no se repite. *Recursos destacados* queda para cuando exista la página de Recursos.

## Fotos (súbelas a Medios con estos nombres EXACTOS)
La plantilla ya apunta a estos archivos. Mientras no existan, se ve un degradado azul con la etiqueta «Foto · …»; en cuanto los subes, aparecen solos (sin tocar Elementor).

| Archivo | Dónde | Sugerencia de búsqueda (Unsplash / Pexels, licencia libre) |
|---|---|---|
| `dmv-inicio-por-que.jpg` | Por qué DMV (vertical 4:5) | "food lab technician", "laboratory powder scale" |
| `dmv-industria-molinos.jpg` | Industrias 01 | "flour mill", "wheat flour industrial" |
| `dmv-industria-panificacion.jpg` | Industrias 02 | "industrial bakery bread production" |
| `dmv-industria-alimentos.jpg` | Industrias 03 | "food processing factory" |
| `dmv-industria-bebidas.jpg` | Industrias 04 | "beverage bottling line" |
| `dmv-industria-nutricion-animal.jpg` | Industrias 05 | "animal feed pellets", "livestock farm" |
| `dmv-juan-pablo-maya.jpg` | Mensaje de la Dirección (avatar circular, cuadrada 600×600) | Foto real de Juan Pablo Maya |
| `dmv-direccion-foto.jpg` | Mensaje de la Dirección, mitad izquierda (vertical 4:5, 1200 px) | Retrato de Juan Pablo Maya o foto de planta / equipo |

Tamaño recomendado: 1600 px de ancho, JPG calidad 75–80 (menos de 350 KB). Si WordPress agrega «-1» al nombre (porque ya existía), bórralo y vuelve a subirlo.

## Header (no cambia nada, solo más aire en el hover)
El header y el footer del sitio NO se tocan con esta plantilla. Único ajuste opcional:
Plantillas → Theme Builder → Header → barra izquierda (contenedor del logo y menú) → Avanzado → CSS personalizado → agrega al final:

```
selector .elementor-nav-menu--main > ul > li{margin:0 4px;}
```

## Instalación (10 min)
1. **Respaldo:** Páginas → Inicio → *Editar con Elementor* → flecha junto a *Publicar* → **Guardar como plantilla** → «Inicio anterior (respaldo)».
2. *Plantillas → Plantillas guardadas → Importar plantillas* → sube `12-inicio.json`.
3. En el editor de Inicio: *Navegador* → borra las 5 secciones actuales.
4. Icono de carpeta (*Añadir plantilla*) → **Mis plantillas** → «Inicio 2026 (DMV)» → *Insertar*.
5. *Actualizar*. Revisa en una ventana de incógnito.

Ajustes de la página (engrane abajo a la izquierda): Diseño = **Elementor Ancho completo**, *Ocultar título* = Sí (ya está así hoy).

## Cómo editar textos
Cada sección es un contenedor con un widget **HTML**. Abre el widget y cambia el texto entre las etiquetas. **No borres** el widget «Estilos y animaciones (no borrar)» del primer contenedor: tiene el diseño de toda la página.

## Por validar antes de publicar
- «30+ años» y la frase «de Deutsche Química a DMV Premixes» (año de fundación).
- **FSSC 22000** vigente a nombre de DMV Premixes.
- **Kosher · Halal**: alcance por producto.
- «Control lote por lote»: alcance del control analítico.

Si algún dato no se puede afirmar, cámbialo en el widget HTML «2 · Franja de confianza» o quita ese bloque.

## Regenerar
`python3 elementor/src/inicio.py`
