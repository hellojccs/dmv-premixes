# Bloque 5 · Soluciones e Industrias (16 páginas)

Textos del informe (capítulo 8). Los puntos marcados [VALIDAR] se quitaron (por ejemplo Twin Oxide,
laboratorio de panificación, lácteos). Todos los botones llevan a `/contactanos/#formulario`.

## 1. Importar las 16 plantillas de una vez
*Plantillas → Plantillas guardadas → Importar plantillas* → elige **soluciones-industrias.zip** → *Importar ahora*.
Aparecen 16 plantillas que empiezan con "DMV - ".

## 2. Páginas generales (ya existen)
| Página | Plantilla |
|---|---|
| Soluciones | DMV - Soluciones (general) |
| Industrias | DMV - Industrias (general) |
Abre cada una con Elementor → borra lo que tenga → carpeta → *Mis plantillas* → Insertar (configuración: **No**) → Actualizar.
Si sale el aviso del widget "Contenido de la entrada", exclúyela en la plantilla verde de "Página individual".

## 3. Páginas de detalle (nuevas)
Para cada fila: *Páginas → Añadir nueva* → **título** → en el panel derecho, *Atributos de página → Superior* (o *Padre*): la página indicada
→ *Enlace permanente*: el slug → *Publicar* → *Editar con Elementor* → insertar la plantilla → *Actualizar*.

| Título | Página superior | Slug | Plantilla |
|---|---|---|---|
| Premezclas nutricionales | Soluciones | `premezclas-nutricionales` | DMV - Solución - Premezclas nutricionales |
| Fortificación de harinas | Soluciones | `fortificacion-de-harinas` | DMV - Solución - Fortificación de harinas |
| Vitaminas y minerales | Soluciones | `vitaminas-y-minerales` | DMV - Solución - Vitaminas y minerales |
| Aminoácidos | Soluciones | `aminoacidos` | DMV - Solución - Aminoácidos |
| Enzimas y mejorantes | Soluciones | `enzimas-y-mejorantes` | DMV - Solución - Enzimas y mejorantes |
| The Fermenters | Soluciones | `the-fermenters` | DMV - Solución - The Fermenters |
| Aditivos e ingredientes funcionales | Soluciones | `aditivos-e-ingredientes-funcionales` | DMV - Solución - Aditivos e ingredientes funcionales |
| Desinfección y tratamiento de agua | Soluciones | `desinfeccion-y-tratamiento-de-agua` | DMV - Solución - Desinfección y tratamiento de agua |
| Capacitación técnica | Soluciones | `capacitacion-tecnica` | DMV - Solución - Capacitación técnica |
| Molinos de trigo y maíz | Industrias | `molinos` | DMV - Industria - Molinos de trigo y maíz |
| Panificación industrial | Industrias | `panificacion` | DMV - Industria - Panificación industrial |
| Alimentos procesados | Industrias | `alimentos` | DMV - Industria - Alimentos procesados |
| Bebidas | Industrias | `bebidas` | DMV - Industria - Bebidas |
| Nutrición animal | Industrias | `nutricion-animal` | DMV - Industria - Nutrición animal |

Así cada página queda en `/soluciones/<slug>/` o `/industrias/<slug>/`, que es la dirección a la que apuntan las tarjetas.

## Pendiente para validar (no publicado)
- Twin Oxide: concentración comercial, registros y alcance de uso.
- Laboratorio de panificación / pruebas de aplicación.
- The Fermenters: productos, dosis y resultados.
- Proveedores homologados, aplicaciones en lácteos y licitaciones institucionales.
