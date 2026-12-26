# 🌐 Canales y failover (todas las rutas) — DiscoveryWeb
### LAN, Tailscale, WireGuard y Cloudflare rankeados y conmutando solos

> Presentación por modo de conexión · DiscoveryWeb · Bocetos etiquetados: diseño, no evidencia.
> Estado actual: Selector Auto/LAN/Tailscale/WireGuard/Cloudflare desplegado ✅ · Ranking/failover pendientes ⏳

---
## Diapositiva 1 · Cómo se verá
- Selector de canal en el Kit: Auto / LAN / Tailscale / WireGuard / Cloudflare, guardado por dispositivo.
- Palomita verde y botón Verificar por canal, con latencia medida en vivo junto a cada ruta.
- En Auto, la mejor ruta se elige sola; si cae, conmuta en menos de 2 s sin perder la sesión.
- Tabla de ranking visible: ruta, ms, estado PASS/CHECK y hora de la última medición.

![Boceto etiquetado](bocetos/06-canales.svg)
*Boceto de diseño — NO es evidencia. La prueba válida es captura real + medición dos veces.*

---
## Diapositiva 2 · Tecnologías que incluye
- LAN directa (la más rápida en casa) con descubrimiento mDNS
- Tailscale/Headscale y WireGuard puro para ruta directa cifrada fuera de casa
- Cloudflare (Pages/túnel/TURN) solo como respaldo público
- Happy Eyeballs: probar rutas en paralelo y quedarse con la primera que responde bien
- Medición RTT continua y ranking por latencia real, no por suposición
- API/WebSocket/HTTP/CLI/MCP por sección, con workflows que devuelven evidencia

---
## Diapositiva 3 · Arquitectura (cómo fluye)
1. Cada canal se prueba con probe propio; verde solo tras dos mediciones buenas.
2. Auto ordena por latencia medida: LAN > Tailscale/WireGuard directo > DERP/Cloudflare.
3. Si la ruta activa degrada o cae, failover <2 s a la siguiente del ranking.
4. Android: una sola VPN activa; el selector respeta esa regla sin pelear con el sistema.

---
## Diapositiva 4 · Implementación en orden
1. Selector de canal ya desplegado en el Kit (guardado en el dispositivo) ✅.
2. Implementar medición RTT/ranking en vivo con palomita y botón Verificar por canal.
3. Happy Eyeballs + failover <2 s probado cortando rutas a propósito, dos veces.
4. Workflows por canal: clic/scroll/zoom/teclado medidos en cada ruta.
5. Tabla PASS/CHECK permanente en Personalizar con hora de medición.

---
## Diapositiva 5 · Rendimiento esperado y cómo se mide
- La ruta manda más que el lenguaje: LAN directa siempre gana a cualquier respaldo por internet.
- Objetivo: failover imperceptible (<2 s) y ranking actualizado con mediciones reales.
- Medición con probe propio dos veces por ruta (LAN / Tailscale / WireGuard / Cloudflare).
- Tabla PASS/CHECK con hora America/Ciudad_Juarez; sin cifras inventadas.

---
## Diapositiva 6 · Seguridad
- Rutas cifradas (WireGuard/Tailscale) para todo lo privado; Cloudflare solo para lo público/respaldo.
- Sin tokens en chat ni repo; API por tarjeta segura y rotación cuando el sistema quede listo.
- Verde solo con probe propio dos veces; relays de otros agentes no cuentan como verificación.

---
## Diapositiva 7 · Cómo se complementa (failover)
Este modo ES el failover de todos los demás: cada modo de conexión hereda el ranking de canales.
- Todos los modos conviven: ninguno sustituye a los demás; el selector de canal y la cápsula los unen.

---
## Diapositiva 8 · Tiempo aproximado y por qué
2–3 días para ranking+failover medidos. Por qué: selector ya existe; falta medición en vivo, conmutación probada y tabla PASS/CHECK.

---
## Diapositiva 9 · Estado y siguiente paso
- Estado: Selector Auto/LAN/Tailscale/WireGuard/Cloudflare desplegado ✅ · Ranking/failover pendientes ⏳
- Siguiente paso inmediato: el primer punto pendiente de la Diapositiva 4, sin pedirle nada a Ricardo.
- Cierre de este modo: captura real en el dispositivo + métricas dos veces + tabla PASS/CHECK.
