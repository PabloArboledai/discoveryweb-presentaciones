# ⚡ Screencast CDP + WebSocket binario — DiscoveryWeb
### El sitio completo de DiscoveryWeb sin corte, con touch inmediato

> Presentación por modo de conexión · DiscoveryWeb · Bocetos etiquetados: diseño, no evidencia.
> Estado actual: Kit/Tiempo real y selector de canal desplegados ✅ · Bridge CDP pendiente ⏳ · Corte a la derecha por corregir ❌

---
## Diapositiva 1 · Cómo se verá
- MEGA y todo DiscoveryWeb completos, sin corte a la derecha, ajustados al viewport real del teléfono.
- Controles píldora celeste mínimos y barra Personalizar a la derecha, ocultables.
- Tocar un enlace abre pestaña interna; deslizar desplaza la página, no una imagen congelada.
- Sin iconos con caracteres raros: tipografía e iconos verificados en captura real.

![Boceto etiquetado](bocetos/03-screencast.svg)
*Boceto de diseño — NO es evidencia. La prueba válida es captura real + medición dos veces.*

---
## Diapositiva 2 · Tecnologías que incluye
- Chrome DevTools Protocol: Page.startScreencast (frames por repaint, ~55 fps)
- WebSocket binario (frames JPEG/WebP sin base64, cola de 1 frame: siempre el más nuevo)
- Input CDP: Input.dispatchTouchEvent / mouse / teclado con ack inmediato
- Viewport emulado 412×915 y devicePixelRatio del teléfono real
- Predicción local del touch para que se sienta instantáneo
- Bridge en ASUS tras LAN/Tailscale; Cloudflare solo respaldo

---
## Diapositiva 3 · Arquitectura (cómo fluye)
1. Chrome en ASUS renderiza DiscoveryWeb con el tamaño exacto del teléfono.
2. CDP empuja cada frame nuevo; el bridge lo manda binario por WebSocket.
3. El teléfono pinta el frame y devuelve touch/teclado al instante.
4. Ack inmediato y descarte de frames viejos: nunca se acumula retraso.

---
## Diapositiva 4 · Implementación en orden
1. Levantar bridge CDP en ASUS conectado al Chrome de DiscoveryWeb (perfil dedicado).
2. Implementar WebSocket binario con cola de 1 frame y ack por frame.
3. Corregir viewport móvil real: sitio completo sin corte, controles ocultos por defecto.
4. Workflows automatizados: clic, scroll, zoom, teclado y enlace→pestaña interna, medidos.
5. Medir latencia en LAN/Tailscale/Cloudflare dos veces por ruta y publicar tabla PASS/CHECK.

---
## Diapositiva 5 · Rendimiento esperado y cómo se mide
- Objetivo: 50–90 ms en tailnet, 120–250 ms por Cloudflare (estimación a verificar midiendo).
- Elimina el polling actual: de pedir foto cada cierto tiempo a recibir frames al instante.
- Medición con probe propio dos veces por ruta (LAN / Tailscale / WireGuard / Cloudflare).
- Tabla PASS/CHECK con hora America/Ciudad_Juarez; sin cifras inventadas.

---
## Diapositiva 6 · Seguridad
- Bridge solo en loopback/LAN/tailnet, nunca puerto abierto a internet.
- Token de sesión por canal seguro; sin credenciales del sitio en el cliente.
- Perfil Chrome dedicado para DiscoveryWeb, separado del uso personal.

---
## Diapositiva 7 · Cómo se complementa (failover)
Si el bridge cae: Tiempo real actual como respaldo inmediato y WebRTC como modo alterno con audio.
- Todos los modos conviven: ninguno sustituye a los demás; el selector de canal y la cápsula los unen.

---
## Diapositiva 8 · Tiempo aproximado y por qué
2–3 días. Por qué: hay que construir el bridge CDP+WS, corregir viewport y medir workflows; el sitio y el Kit ya existen.

---
## Diapositiva 9 · Estado y siguiente paso
- Estado: Kit/Tiempo real y selector de canal desplegados ✅ · Bridge CDP pendiente ⏳ · Corte a la derecha por corregir ❌
- Siguiente paso inmediato: el primer punto pendiente de la Diapositiva 4, sin pedirle nada a Ricardo.
- Cierre de este modo: captura real en el dispositivo + métricas dos veces + tabla PASS/CHECK.
