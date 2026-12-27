# 🔊 Atajos volumen Vivo — DiscoveryWeb
### Vol- graba, Vol+ envía: cómo funciona, latencia y estado real

> Presentación DiscoveryWeb · Bocetos etiquetados: diseño, no evidencia.
> Estado actual: DESACTIVADO hasta prueba física seguida de Ricardo (19:45 MST no grabó/envió; 19:45 envió una vez, latencia alta por analizar)

---
## Diapositiva 1 · Qué hace
- Volumen ABAJO una prensa: empieza a grabar tu audio en Muse.
- Volumen ARRIBA una prensa: envía ese audio, solo si de verdad estás grabando.
- Sin doble clic. Tu volumen se restaura: el atajo no te cambia el volumen.
- Palabras cielo azul / pájaro azul: terminaste, ciclo completo.

---
## Diapositiva 2 · Las piezas
- Vivo V2341: teclas físicas de volumen y pantalla Muse 1080x2400.
- ASUS: vigilante atajos volumen escuchando siempre, tarea al iniciar sesión y loop que lo relanza.
- ADB inalámbrico: puente ASUS-Vivo por WiFi, eventos de tecla y taps.
- Key Mapper en el celular: ruta instantánea sin ASUS, trigger físico pendiente.
- Jabra: izquierdo grabar, derecho enviar, misma lógica de seguridad.

---
## Diapositiva 3 · Flujo Vol- grabar
1. Presionas Vol- y el evento llega al vigilante en ASUS por ADB.
2. Verifica estado real: no grabando, sin teclado, sin stop café ni puntos trabajando.
3. SafeTap toca solo el micrófono 970,2026, único punto permitido.
4. Muse abre dictado y grabas; gracia de segundos para que arranque.

---
## Diapositiva 4 · Flujo Vol+ enviar
1. Presionas Vol+ hablando: el vigilante confirma grabación real del sistema.
2. Confirma flecha café de enviar con anclas de píxel en pantalla.
3. SafeTap toca solo 970,2026 y el audio se envía de verdad.
4. Si no grabas, Vol+ no toca nada: cero envíos accidentales.

---
## Diapositiva 5 · Nunca stop, fail-closed
- Stop dictado 843,2031 y cancelar: zona prohibida, jamás se tocan.
- Cuadrado blanco café o puntos trabajando: cero tap en ambas teclas.
- Ancla no leída o duda: cero tap. Ante duda, no actúa.
- Respeto: mientras grabas o escribes, cero toques salvo tu Vol+.

---
## Diapositiva 6 · Latencia: de dónde sale
- Cada verificación por ADB cuesta: spawn 87 ms, ajustes 106 ms medidos.
- Dump de pantalla antiguo: 3 a 4 segundos, encolaba clics y parecía doble.
- Captura de evidencia bloqueante: ciclo 0.9 a 1.7 segundos.
- Arranque de grabación del teléfono: hasta 1.7 segundos tras el tap.
- WiFi/ADB débil o Vivo fuera de ADB: eventos tardíos o perdidos.

---
## Diapositiva 7 · Optimizaciones hechas y pendientes
- Hecho: shell ADB persistente RTT 10 ms, tap primero, evidencia async.
- Hecho: estado real por audio del sistema 95 a 170 ms, sin dump lento.
- Hecho: anclas de píxel rápidas y debounce corto, eventos viejos descartados.
- Pendiente: Key Mapper en celular instantáneo sin pasar por ASUS.
- Pendiente: medir tu prensa física con log ms y bajar cada tramo.

---
## Diapositiva 8 · Failover y checkpoints
- Escalera: 1 Key Mapper celular, 2 vigilante ASUS, 3 ADB directo estable.
- Primer estable v6 confirmado por Ricardo 01:00 MST, checkpoint guardado.
- Cada versión v7 a v10 con respaldo anterior y hash idéntico local/ASUS.
- Si una versión falla, se regresa al checkpoint, nunca se pierde el estable.

---
## Diapositiva 9 · Estado real hoy
- 19:45 MST Ricardo: Vol- no grabó y Vol+ no envió; luego envió una vez.
- Diagnóstico: latencia alta probable, reparación urgente en curso.
- Estado honesto: DESACTIVADO hasta prueba física seguida que grabe y envíe.
- Nada de ACTIVADO por papel: manda tu dedo y la evidencia en vivo.

---
## Diapositiva 10 · Cómo se cierra en verde
1. Causa de latencia medida por tramo con log de tu prensa real.
2. Optimización aplicada con checkpoint previo y hash verificado.
3. Prueba Ricardo: Vol- graba, hablar, Vol+ envía, varias veces seguidas.
4. Repetir fuera de la app y con Jabra; captura real y tabla PASS/CHECK.
