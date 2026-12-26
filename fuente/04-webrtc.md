# 🎥 WebRTC espejo audio + video — DiscoveryWeb
### Video y audio juntos y sincronizados, con canal de datos para touch

> Presentación por modo de conexión · DiscoveryWeb · Bocetos etiquetados: diseño, no evidencia.
> Estado actual: Diseño e investigación listos ✅ · Extensión/cliente pendientes ⏳ · Panel PTT por montar ⏳

---
## Diapositiva 1 · Cómo se verá
- La pestaña o pantalla remota como video en vivo, con el audio de YouTube sincronizado.
- Touch sobre el video controla la página; panel de voz PTT para audífonos encima del espejo.
- Indicador de canal activo (LAN/Tailscale/Cloudflare) y calidad en vivo, mínimo y ocultable.
- Pantalla completa sin barras; controles aparecen solo al tocar el borde.

![Boceto etiquetado](bocetos/04-webrtc.svg)
*Boceto de diseño — NO es evidencia. La prueba válida es captura real + medición dos veces.*

---
## Diapositiva 2 · Tecnologías que incluye
- Extensión MV3 con tabCapture: captura audio+video de la pestaña en ASUS
- WebRTC: SRTP para medios, SCTP DataChannel para touch/teclado
- Códecs VP9/H.264 + Opus, decodificación hardware MediaCodec en el teléfono
- ICE/STUN para ruta directa; TURN de Cloudflare solo como respaldo
- Señalización por WebSocket tras LAN/Tailscale con token de sesión
- WebTransport/QUIC como evolución del canal de input

---
## Diapositiva 3 · Arquitectura (cómo fluye)
1. La extensión captura la pestaña DiscoveryWeb/YouTube en ASUS.
2. WebRTC negocia ruta: LAN directa primero, Tailscale después, TURN al final.
3. Teléfono decodifica por hardware a SurfaceView, sin copias por CPU.
4. DataChannel devuelve touch/teclado y voz PTT con latencia mínima.

---
## Diapositiva 4 · Implementación en orden
1. Construir extensión MV3 tabCapture + señalización WebSocket en ASUS.
2. Cliente en la cápsula móvil: RTCPeerConnection + MediaCodec + SurfaceView.
3. Panel PTT de voz sobre el mismo canal; fixtures de audio dos veces.
4. Medir latencia y sincronía audio/video en LAN/Tailscale/TURN, dos veces por ruta.
5. Failover automático de ruta en menos de 2 s con indicador visible.

---
## Diapositiva 5 · Rendimiento esperado y cómo se mide
- Objetivo: 80–200 ms en LAN, 150–350 ms por internet (estimación a verificar midiendo).
- Único modo con audio+video de pestaña sincronizados de forma nativa.
- Medición con probe propio dos veces por ruta (LAN / Tailscale / WireGuard / Cloudflare).
- Tabla PASS/CHECK con hora America/Ciudad_Juarez; sin cifras inventadas.

---
## Diapositiva 6 · Seguridad
- Medios cifrados SRTP de extremo a extremo; señalización con token por canal seguro.
- Captura solo de la pestaña autorizada, con indicador visible de captura activa.
- TURN sin credenciales en chat/repo; rotación por canal seguro.

---
## Diapositiva 7 · Cómo se complementa (failover)
Si WebRTC no negocia: screencast CDP para el sitio y Moonlight para escritorio completo.
- Todos los modos conviven: ninguno sustituye a los demás; el selector de canal y la cápsula los unen.

---
## Diapositiva 8 · Tiempo aproximado y por qué
3–5 días. Por qué: extensión, señalización, cliente nativo y medición de sincronía; es el modo con más piezas nuevas.

---
## Diapositiva 9 · Estado y siguiente paso
- Estado: Diseño e investigación listos ✅ · Extensión/cliente pendientes ⏳ · Panel PTT por montar ⏳
- Siguiente paso inmediato: el primer punto pendiente de la Diapositiva 4, sin pedirle nada a Ricardo.
- Cierre de este modo: captura real en el dispositivo + métricas dos veces + tabla PASS/CHECK.
