# Bloque 2 — Nuevo Inicio

Archivo: `elementor/plantillas/12-inicio.json` (también en Archivos del proyecto → `dmv-premixes/plantillas/12-inicio.json`).
Vista previa con animaciones: `prototipo/inicio-v2.html`.

## Qué trae (orden del informe, cap. 8)
1. **Hero** azul: partículas que se mezclan y forman el símbolo DMV (reaccionan al cursor), H1 «Precisión en cada formulación», 2 botones.
2. **Franja de confianza** (sustituye la franja de logos de ejemplo): 30+ años · FSSC 22000 · Kosher/Halal · NOM-247.
3. **Por qué DMV**: el título se revela palabra por palabra (Color Swipe Reveal) + 4 diferenciadores.
4. **Cómo trabajamos**: 4 pasos con línea de progreso al hacer scroll.
5. **Soluciones**: lista de 6 líneas con relleno Royal Blue al pasar el cursor.
6. **Industrias**: 5 tarjetas apiladas con el símbolo DMV.
7. **Acompañamiento técnico**.
8. **Mensaje de la Dirección** (cita con revelado).
9. **Cierre comercial**: Iniciar un proyecto + WhatsApp.

El newsletter ya está en el footer, por eso no se repite. *Recursos destacados* queda para cuando exista la página de Recursos.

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
- Firma de la cita: «Dirección General · DMV Premixes» (¿nombre de la persona?).

Si algún dato no se puede afirmar, cámbialo en el widget HTML «2 · Franja de confianza» o quita ese bloque.

## Regenerar
`python3 elementor/src/inicio.py`
