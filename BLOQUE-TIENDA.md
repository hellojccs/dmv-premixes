# Tienda DMV · WooCommerce + Stripe

Ruta: tienda dentro del mismo WordPress, con WooCommerce, plantillas de Elementor Pro y el estilo DMV.
Vista previa del diseño: `prototipo/tienda.html` (catálogo, ficha, carrito lateral, checkout y confirmación).

## Decisiones tomadas
| Tema | Decisión |
|---|---|
| Pasarela | Stripe: tarjeta y OXXO. SPEI con "Transferencia bancaria" de WooCommerce (CLABE de la empresa, confirmación manual). El plugin oficial de Stripe para WooCommerce no ofrece SPEI. |
| Precios | Con IVA incluido (16 %). |
| Factura | CFDI 4.0 en cada venta: RFC, razón social, régimen fiscal, uso del CFDI y CP fiscal en el checkout. |
| Envío | Tarifa fija **[DEFINIR monto; en la vista previa: $250]** + opción "Flete a cotizar". |
| Catálogo | 5 enzimas de 1 kg (datos y precios de la tienda actual de Deutsche Química). |

## Pasos

### 1. Instalar (Plugins → Añadir nuevo)
1. **WooCommerce**. En el asistente: México, MXN, "Vendo productos físicos". Omite Jetpack y extensiones sugeridas.
2. **WooCommerce Stripe Payment Gateway** (de WooCommerce).
3. Para la factura, un plugin de campos fiscales y timbrado: Facturama, Factura.com o el de tu PAC. Si todavía no hay PAC, crea los campos con **Checkout Field Editor** y timbra a mano desde el pedido.

### 2. Ajustes de WooCommerce → Ajustes
- **General:** moneda MXN, separador de miles ",", decimal ".", 2 decimales.
- **Impuestos:** activar. "Precios introducidos con impuestos: Sí". Tarifa estándar MX 16 %. Mostrar precios con impuestos incluidos en tienda y carrito.
- **Envío:** zona "México" con dos métodos:
  - Precio fijo → "Envío estándar" → monto [DEFINIR], tributable.
  - Recogida local o Precio fijo $0 → renombrar a "Flete a cotizar". En la descripción: "Te enviamos el costo antes de cobrarlo".
- **Pagos:**
  - Stripe → conectar la cuenta de Stripe (lo haces tú, con tu acceso) → activar Tarjeta y OXXO. Primero en modo de prueba.
  - Transferencia bancaria directa → título "Transferencia SPEI", con la CLABE de la empresa.
- **Cuentas y privacidad:** permitir comprar sin cuenta; ofrecer crear cuenta al final.
- **Avanzado → Páginas:** Carrito, Finalizar compra y Mi cuenta (las crea WooCommerce). Usa el checkout de bloques (viene por defecto).

### 3. Productos
WooCommerce → Productos → Importar → `tienda/productos-woocommerce.csv`.
Crea 5 productos simples con SKU, precio con IVA, categoría "Enzimas > Panificación", etiquetas por beneficio (los filtros de la tienda) y atributos Actividad, Dosis sugerida y Presentación.
Después, en cada producto: foto principal (cuando la tengas) y la ficha técnica PDF en la descripción.

### 4. Diseño (Elementor Pro → Theme Builder)
Las plantillas se arman con el HTML y CSS de la vista previa, conectadas a los widgets de WooCommerce:
- **Archivo de productos** (condición: Tienda): hero azul + filtros + grid de tarjetas.
- **Producto individual** (condición: Todos los productos): galería, precio, cantidad, agregar, especificaciones, calculadora de dosis y relacionados.
- **Mini carrito lateral**: widget "Carrito de menú" de Elementor Pro en el header, en modo panel lateral, en lugar del carrito visual actual.
- **Checkout**: estilos del checkout de bloques (paso siguiente: CSS listo para pegar).

### 5. Velocidad
- Caché de página (LiteSpeed Cache o el de GoDaddy) excluyendo Carrito, Checkout y Mi cuenta.
- Imágenes en WebP de 1200 px como máximo.
- No cargar scripts de WooCommerce fuera de la tienda (Perfmatters o un snippet).

### 6. Antes de abrir
- Compra de prueba en modo de prueba de Stripe con tarjeta, OXXO y SPEI.
- Revisar correos de pedido (logo y colores DMV) y que el IVA salga desglosado.
- Pasar Stripe a modo real.

## Por validar con Juanky
- Monto de la tarifa fija de envío.
- Compra mínima o tope para "Flete a cotizar" (la vista previa sugiere más de 25 kg).
- PAC o servicio de facturación que usan hoy.
- Fichas técnicas y hojas de seguridad en PDF de cada enzima.
- Fotos de producto (la vista previa usa empaques ilustrados con la marca DMV).
