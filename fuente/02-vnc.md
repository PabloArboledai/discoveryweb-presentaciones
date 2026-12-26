# 🖥️ VNC completo y parecidos — DiscoveryWeb
### Administración universal: ver y controlar cualquier pantalla, en ambas direcciones

> Presentación por modo de conexión · DiscoveryWeb · Bocetos etiquetados: diseño, no evidencia.
> Estado actual: Vivo: AVNC + droidVNC-NG instalados ✅ · ASUS/ThinkPad: servidor VNC pendiente ⏳ · Honor: almacenamiento ❌

---
## Diapositiva 1 · Cómo se verá
- Pantalla completa del equipo remoto con cursor visible, pensada para administrar, no para jugar.
- En el teléfono: AVNC muestra ASUS/ThinkPad; droidVNC-NG permite ver el teléfono desde la PC.
- Barra de teclas especiales (Esc, Ctrl, Alt, F1–F12) desplegable, oculta por defecto.
- Zoom con dos dedos y desplazamiento del cursor relativo o absoluto, configurable.

![Boceto etiquetado](bocetos/02-vnc.svg)
*Boceto de diseño — NO es evidencia. La prueba válida es captura real + medición dos veces.*

---
## Diapositiva 2 · Tecnologías que incluye
- AVNC (cliente Android, ya instalado en Vivo) + droidVNC-NG (servidor Android, ya instalado)
- Servidor VNC en Windows (TightVNC/UltraVNC) o puente por SSH en ASUS/ThinkPad
- Protocolo RFB con codificaciones Tight/ZRLE/Hextile y compresión adaptable
- RDP como parecido nativo Windows (aFreeRDP en catálogo) para sesión separada
- RustDesk y AnyDesk como respaldos con su propio transporte
- Túnel SSH / Tailscale / WireGuard: VNC nunca expuesto directo a internet

---
## Diapositiva 3 · Arquitectura (cómo fluye)
1. Servidor VNC captura pantalla y envía solo rectángulos que cambiaron.
2. Cliente AVNC pinta, escala y traduce touch a eventos de mouse/teclado RFB.
3. Ruta: LAN directa > Tailscale/WireGuard > túnel SSH; Cloudflare solo último respaldo.
4. Dirección inversa: droidVNC-NG en el teléfono, cliente VNC en la PC.

---
## Diapositiva 4 · Implementación en orden
1. Instalar/configurar servidor VNC en ASUS y ThinkPad con contraseña por canal seguro.
2. Crear perfiles AVNC en Vivo: ASUS-LAN, ASUS-Tailscale, ThinkPad-LAN, ThinkPad-Tailscale.
3. Probar clic, arrastre, teclado, zoom y teclas especiales; medir respuesta dos veces por perfil.
4. Activar droidVNC-NG en Vivo y verlo desde ASUS/ThinkPad (dirección inversa).
5. Repetir en Honor tras liberar almacenamiento; documentar cada perfil con captura real.

---
## Diapositiva 5 · Rendimiento esperado y cómo se mide
- Administración cómoda en LAN/Tailscale; no es el modo para video ni juegos (para eso Moonlight).
- Ventaja: funciona en todo, consume poco y rescata equipos cuando otros modos fallan.
- Medición con probe propio dos veces por ruta (LAN / Tailscale / WireGuard / Cloudflare).
- Tabla PASS/CHECK con hora America/Ciudad_Juarez; sin cifras inventadas.

---
## Diapositiva 6 · Seguridad
- Contraseña VNC fuerte guardada solo en el baúl/canal seguro, nunca en chat ni repo.
- Puerto VNC solo en LAN/tailnet o tras túnel SSH; jamás abierto a internet.
- Sesiones sin cerrar lo de nadie; acceso con identidad propia.

---
## Diapositiva 7 · Cómo se complementa (failover)
VNC es el respaldo universal: si Moonlight/WebRTC/screencast fallan, VNC entra a administrar y reparar.
- Todos los modos conviven: ninguno sustituye a los demás; el selector de canal y la cápsula los unen.

---
## Diapositiva 8 · Tiempo aproximado y por qué
~1 día para ASUS+ThinkPad+Vivo en ambas direcciones. Por qué: clientes ya instalados; falta servidor, perfiles y medición.

---
## Diapositiva 9 · Estado y siguiente paso
- Estado: Vivo: AVNC + droidVNC-NG instalados ✅ · ASUS/ThinkPad: servidor VNC pendiente ⏳ · Honor: almacenamiento ❌
- Siguiente paso inmediato: el primer punto pendiente de la Diapositiva 4, sin pedirle nada a Ricardo.
- Cierre de este modo: captura real en el dispositivo + métricas dos veces + tabla PASS/CHECK.
