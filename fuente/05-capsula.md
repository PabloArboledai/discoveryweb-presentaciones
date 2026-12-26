# 🫧 Cápsula DiscoveryWeb (escritorio y móvil) — DiscoveryWeb
### App propia pantalla completa que exprime GPU, CPU y RAM de cada equipo

> Presentación por modo de conexión · DiscoveryWeb · Bocetos etiquetados: diseño, no evidencia.
> Estado actual: Investigación y paquete listos ✅ · Compilación/instalación pendientes ⏳ · Honor bloqueado por espacio ❌

---
## Diapositiva 1 · Cómo se verá
- DiscoveryWeb pantalla completa como app propia, sin barra de navegador ni pestañas ajenas.
- En ThinkPad: ventana kiosk dedicada; en Vivo/Honor: app nativa a pantalla completa.
- Selector de canal y perfiles Máxima/Equilibrado/Ligero dentro de Personalizar.
- Arranque directo al sitio completo, con shell local instantáneo mientras carga la red.

![Boceto etiquetado](bocetos/05-capsula.svg)
*Boceto de diseño — NO es evidencia. La prueba válida es captura real + medición dos veces.*

---
## Diapositiva 2 · Tecnologías que incluye
- Escritorio: Rust + Tao + Wry sobre WebView2 (Chromium del sistema), instalador 1–3 MB
- Móvil: Kotlin nativo Compose + WebView Chromium + libwebrtc/MediaCodec hardware
- GPU: rasterización GPU, zero-copy, WebGPU, Vulkan/OpenGL ES según equipo
- RAM dedicada con presupuesto adaptativo: Job Object Windows ~70% y prioridad AboveNormal
- Caché grande en SSD, preconnect y service worker para arranque instantáneo
- Servidor local Ktor (móvil) para estado/archivos/clipboard en LAN/Tailscale
- Servo/Verso como rama experimental A/B; CEF solo si WebView2 bloquea algo; Electron descartado

---
## Diapositiva 3 · Arquitectura (cómo fluye)
1. La cápsula abre DiscoveryWeb por la mejor ruta: LAN > Tailscale/WireGuard > Cloudflare.
2. Perfil Máxima: prioridad alta, GPU completa, caché 2 GB, sin throttling en segundo plano.
3. Presupuesto de RAM adaptativo: exprime sin provocar paging ni ahogar el sistema.
4. Dentro viven screencast, WebRTC, VNC y Moonlight como modos conmutables.

---
## Diapositiva 4 · Implementación en orden
1. Compilar cápsula Rust en la nube (GitHub Actions + espejo GitLab), nunca en ThinkPad/ASUS.
2. Instalar en ThinkPad por SSH con hash SHA-256 verificado; medir arranque/RAM/input dos veces.
3. Compilar cápsula Kotlin en la nube e instalar APK firmado en Vivo sin robar foco.
4. Perfiles de potencia y selector de canal guardados por dispositivo.
5. Honor al liberar almacenamiento; rama Servo A/B con la misma URL.

---
## Diapositiva 5 · Rendimiento esperado y cómo se mide
- Instalador escritorio 1–3 MB; RAM real 140–340 MB (árbol Chromium), Rust ~6 MB.
- Reservar 90% de RAM sin usarla no acelera y provoca paging: presupuesto adaptativo es lo máximo útil.
- Medición con probe propio dos veces por ruta (LAN / Tailscale / WireGuard / Cloudflare).
- Tabla PASS/CHECK con hora America/Ciudad_Juarez; sin cifras inventadas.

---
## Diapositiva 6 · Seguridad
- Firma de instalador/APK y SHA-256 verificado antes de instalar.
- Sin secretos dentro de la cápsula; sesión por canal seguro y baúl cuando esté verde.
- Actualizaciones desde CI propio con artefactos verificados.

---
## Diapositiva 7 · Cómo se complementa (failover)
La cápsula es el contenedor: si un modo interno falla, conmuta a otro sin salir de la app.
- Todos los modos conviven: ninguno sustituye a los demás; el selector de canal y la cápsula los unen.

---
## Diapositiva 8 · Tiempo aproximado y por qué
~1 semana para escritorio+móvil medidos. Por qué: dos apps nativas, CI en nube, perfiles de potencia y medición en ThinkPad/Vivo.

---
## Diapositiva 9 · Estado y siguiente paso
- Estado: Investigación y paquete listos ✅ · Compilación/instalación pendientes ⏳ · Honor bloqueado por espacio ❌
- Siguiente paso inmediato: el primer punto pendiente de la Diapositiva 4, sin pedirle nada a Ricardo.
- Cierre de este modo: captura real en el dispositivo + métricas dos veces + tabla PASS/CHECK.
