# 🌙 Moonlight + Sunshine — DiscoveryWeb
### Espejo de escritorio a máxima velocidad, como videojuego en streaming

> Presentación por modo de conexión · DiscoveryWeb · Bocetos etiquetados: diseño, no evidencia.
> Estado actual: Vivo: Moonlight instalado ✅ · ASUS: Sunshine pendiente ⏳ · Honor: bloqueado por almacenamiento ❌

---
## Diapositiva 1 · Cómo se verá
- Escritorio completo de ASUS/ThinkPad en pantalla completa del teléfono, sin barras del navegador.
- Movimiento fluido tipo videojuego: ventana, cursor y video se mueven sin tirones perceptibles en red local.
- Touch actúa como mouse/teclado; controles táctiles superpuestos solo cuando se piden, ocultos por defecto.
- Audio del equipo remoto sincronizado con la imagen.

![Boceto etiquetado](bocetos/01-moonlight.svg)
*Boceto de diseño — NO es evidencia. La prueba válida es captura real + medición dos veces.*

---
## Diapositiva 2 · Tecnologías que incluye
- Sunshine (servidor, código abierto) en ASUS/ThinkPad/Lenovo/HP CPU
- Moonlight (cliente) en Vivo/Honor — ya instalado en Vivo
- Codificación por hardware: Intel Quick Sync / NVENC / AMF según GPU de cada equipo
- H.264 / HEVC / AV1 según soporte, UDP de baja latencia, FEC para pérdida de paquetes
- mDNS/Bonjour para descubrir equipos en LAN; Tailscale/WireGuard para fuera de casa
- Input: touch, mouse, teclado y gamepad por canal de control de baja latencia

---
## Diapositiva 3 · Arquitectura (cómo fluye)
1. Sunshine captura el framebuffer y lo codifica con la GPU (sin cargar la CPU).
2. Video/audio viajan por UDP directo: LAN primero, Tailscale/WireGuard después.
3. Moonlight decodifica por hardware (MediaCodec) y pinta a pantalla completa.
4. Touch/teclado regresan por el canal de control; el equipo remoto ejecuta la acción.

---
## Diapositiva 4 · Implementación en orden
1. Instalar Sunshine en ASUS (primero) y ThinkPad, sin robar foco ni cerrar sesiones.
2. Emparejar Moonlight del Vivo con PIN de emparejamiento local (una sola vez por equipo).
3. Medir latencia input→frame y fps en LAN, Tailscale y Cloudflare-respaldo, dos veces por ruta.
4. Ajustar bitrate/resolución por perfil: Máxima / Equilibrado / Ligero.
5. Repetir en Honor cuando se libere almacenamiento (hoy 106G/106G).
6. Registrar evidencia real: captura del teléfono + métricas, nunca bocetos.

---
## Diapositiva 5 · Rendimiento esperado y cómo se mide
- Objetivo LAN: 5–15 ms de latencia de red + codificación hardware; 60 fps estables.
- Objetivo Tailscale directo: experiencia fluida para escritorio y video.
- Se mide, no se promete: cada cifra final sale de probe propio dos veces.
- Medición con probe propio dos veces por ruta (LAN / Tailscale / WireGuard / Cloudflare).
- Tabla PASS/CHECK con hora America/Ciudad_Juarez; sin cifras inventadas.

---
## Diapositiva 6 · Seguridad
- Emparejamiento con PIN local; sin exponer Sunshine a internet abierto.
- Fuera de LAN solo por Tailscale/WireGuard; Cloudflare nunca como ruta de video principal.
- Sin credenciales en chat ni en archivos del repo; secretos solo por canal seguro.

---
## Diapositiva 7 · Cómo se complementa (failover)
Si Moonlight no conecta: VNC para administrar, RustDesk como respaldo, screencast para el sitio. Moonlight es el modo rápido, no el único.
- Todos los modos conviven: ninguno sustituye a los demás; el selector de canal y la cápsula los unen.

---
## Diapositiva 8 · Tiempo aproximado y por qué
~1 día de trabajo efectivo para ASUS+Vivo. Por qué: cliente ya instalado en Vivo; falta Sunshine, emparejamiento y medición. Honor depende de liberar espacio.

---
## Diapositiva 9 · Estado y siguiente paso
- Estado: Vivo: Moonlight instalado ✅ · ASUS: Sunshine pendiente ⏳ · Honor: bloqueado por almacenamiento ❌
- Siguiente paso inmediato: el primer punto pendiente de la Diapositiva 4, sin pedirle nada a Ricardo.
- Cierre de este modo: captura real en el dispositivo + métricas dos veces + tabla PASS/CHECK.
