# Bloque 1 · Limpieza urgente (Fase 0 del informe)

Objetivo: que hoy el sitio no muestre nada falso, de prueba o roto, antes de rediseñar.
Todo se hace desde el panel de WordPress. Marca cada casilla al terminar.

## 1. Quitar lo que no es real
- [ ] **Franja de logos de clientes** (Inicio, debajo del hero): son marcas ficticias que hicimos de ejemplo.
      Inicio → Editar con Elementor → clic derecho en la franja → **Ocultar** en los 3 dispositivos (o Eliminar).
      Más adelante la reemplaza la *Franja de confianza* (30 años, FSSC 22000, NOM-247) cuando se validen los datos.
- [ ] **Testimonio "Nombre Apellido"** en las páginas internas: lo resolvemos en el paso 3.
- [ ] **Carrito del header**: Theme Builder → Header → botón del carrito → clic derecho → **Eliminar**.
      (El informe recomienda quitarlo: no hay tienda y confunde al comprador industrial.)

## 2. Quitar contenido de prueba
- [ ] **Entradas → "Hello world!"** → Papelera (y vacía la papelera).
- [ ] **Páginas** → *Pagina Prueba*, *Mantenimiento*, *Sample Page* → pasar a **Borrador** o Papelera.
- [ ] Ajustes → Comentarios: desmarca "Permitir comentarios" (evita el comentario de ejemplo y spam).

## 3. Páginas internas que repiten el bloque genérico
Nosotros, Soluciones, Industrias, Calidad y Contáctanos muestran el mismo bloque "¿Por qué DMV Premixes?"
con "Nombre Apellido". Mientras escribimos cada página (Bloque 3), dos opciones:
- **A (recomendada):** en cada página, cambiar "Nombre Apellido" por **Juan Pablo Maya, Director General**
  y dejar el bloque como está; así nada se ve falso y no se rompen los enlaces del menú.
- **B:** pasar esas 5 páginas a Borrador y quitar del menú las que no tengan contenido. Más limpio,
  pero el menú queda casi vacío.

## 4. Enlaces del footer en "#"
Theme Builder → Footer → lista **Explora** → *Contenido*:
- [ ] **Blog** y **Certificaciones**: eliminarlos por ahora (vuelven cuando existan Recursos y Calidad).
- [ ] **Política de Privacidad**: cambiar el texto a **Aviso de Privacidad** y el enlace a `/aviso-de-privacidad/`.
- [ ] **Ubicación**: enlace a Google Maps (activa *Abrir en nueva ventana*):
      `https://www.google.com/maps/search/?api=1&query=Nicol%C3%A1s+San+Juan+165+Del+Valle+Benito+Ju%C3%A1rez+CDMX`
- [ ] En la columna **Contacto**, *Solicitar Asesoría* → `/contactanos/#formulario`.
(Si prefieres, `elementor/plantillas/03-footer.json` ya trae estos cambios; pero editar a mano es más rápido que reimportar.)

## 5. Aviso de Privacidad
Plantilla: `elementor/plantillas/08-aviso-de-privacidad.json` (texto también en `elementor/textos/aviso-de-privacidad.html`).
- [ ] *Plantillas → Plantillas guardadas → Importar plantillas* → `08-aviso-de-privacidad.json`.
- [ ] *Páginas → Añadir nueva* → título **Aviso de Privacidad** → en *Enlace permanente* deja `aviso-de-privacidad`.
- [ ] *Editar con Elementor* → ícono de carpeta → *Mis plantillas* → **DMV - Aviso de Privacidad** → Insertar
      (si pregunta por la configuración del documento → **No**) → **Publicar**.
- [ ] La razón social todavía no es la final: cuando cambie, actualiza el primer párrafo. Antes de lanzar, que lo revise un abogado.

## 6. Formulario en Contáctanos
Plantilla: `elementor/plantillas/07-contacto.json` (formulario de inicio de proyecto del informe, con todos sus campos).
- [ ] Importa `07-contacto.json` igual que en el paso 5.
- [ ] Abre **Contáctanos** con Elementor → borra el bloque genérico "¿Por qué DMV Premixes?" → inserta **DMV - Contacto** → **Actualizar**.
- [ ] Clic en el formulario → *Acciones después de enviar*: confirma que está **Correo electrónico** (a `contacto@dmvpremixes.com`)
      y agrega **Recopilar envíos** para que cada solicitud quede guardada también en *Elementor → Envíos*.
- [ ] **Prueba real:** envía una solicitud desde el sitio publicado y confirma que llega a `contacto@dmvpremixes.com`
      (revisa spam). Si no llega, instala **WP Mail SMTP** y conéctalo a la cuenta de correo del dominio.

## 7. Revisión en celular
El informe detectó desborde horizontal en 375 px (el contenido mide 390 px), el título y el texto de
"Nuestro portafolio" encimados durante la animación, y siete H2 vacíos en Inicio. Lo reviso yo en el sitio
publicado cuando termines los pasos 1 a 4 (quitar el carrito puede corregir parte del desborde).

## Para cerrar el bloque
Abre el sitio en una ventana de incógnito y revisa que no quede ningún "#", logo ficticio, "Nombre Apellido" ni "Hello world!".

## Envío de correos (resuelto el 8 dic 2026)
- El hosting de GoDaddy bloquea SMTP saliente (puertos 25/587), así que el formulario envía con **Brevo** (API por HTTPS) vía **WP Mail SMTP**.
- Dominio `dmvpremixes.com` autenticado en Brevo (registros DNS automáticos en GoDaddy).
- Clave API "WordPress": acceso restringido a *Emails transaccionales*. **Caduca el 8 dic 2027 o tras 90 días sin uso**:
  manda una prueba mensual desde *WP Mail SMTP → Herramientas → Prueba de correo* y renueva la clave antes de que venza.
- Plan gratuito de Brevo: 300 correos al día.
