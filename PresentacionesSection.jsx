/**
 * PresentacionesSection.jsx — Sección «Presentaciones» de DiscoveryWeb (barra izquierda).
 * Consulta el álbum de imágenes desde GitHub (repo público, sin token en el cliente):
 *   https://raw.githubusercontent.com/PabloArboledai/discoveryweb-presentaciones/main/manifest.json
 * Libros por modo, visor pantalla completa, teclado (←/→/Esc/F), touch (deslizar) y precarga.
 * Bocetos de diseño etiquetados en cada imagen: NO evidencia.
 */
import { useCallback, useEffect, useRef, useState } from 'react'

const BASE = 'https://raw.githubusercontent.com/PabloArboledai/discoveryweb-presentaciones/main/'
const btn = { minHeight: 44, padding: '8px 16px', borderRadius: 999, cursor: 'pointer',
  border: '1px solid rgba(125,211,252,.45)', background: 'rgba(14,116,233,.18)',
  color: '#e0f2fe', fontSize: 15, fontWeight: 600 }

export default function PresentacionesSection() {
  const [libros, setLibros] = useState([])
  const [error, setError] = useState('')
  const [libro, setLibro] = useState(null)   // índice de libro abierto
  const [pagina, setPagina] = useState(0)
  const zonaRef = useRef(null)
  const touchRef = useRef(null)

  useEffect(() => {
    let vivo = true
    fetch(BASE + 'manifest.json', { cache: 'no-cache' })
      .then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json() })
      .then((d) => { if (vivo) setLibros(d.libros || []) })
      .catch((e) => { if (vivo) setError('No se pudo consultar GitHub: ' + e.message) })
    return () => { vivo = false }
  }, [])

  const actual = libro != null ? libros[libro] : null
  const total = actual ? actual.imagenes.length : 0
  const ir = useCallback((d) => {
    setPagina((p) => Math.min(Math.max(p + d, 0), Math.max(total - 1, 0)))
  }, [total])

  useEffect(() => {  // precarga de la siguiente imagen
    if (actual && actual.imagenes[pagina + 1]) {
      const im = new Image(); im.src = BASE + actual.imagenes[pagina + 1].archivo
    }
  }, [actual, pagina])

  useEffect(() => {
    const onKey = (e) => {
      if (libro == null) return
      if (e.key === 'ArrowRight' || e.key === ' ') ir(1)
      else if (e.key === 'ArrowLeft') ir(-1)
      else if (e.key === 'Escape') setLibro(null)
      else if (e.key.toLowerCase() === 'f') pantallaCompleta()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [libro, ir])

  const pantallaCompleta = () => {
    const el = zonaRef.current
    if (!el) return
    if (document.fullscreenElement) document.exitFullscreen().catch(() => {})
    else el.requestFullscreen?.().catch(() => {})
  }

  if (actual) {
    const img = actual.imagenes[pagina]
    return (
      <div ref={zonaRef} style={{ position: 'relative', width: '100%', height: '100%',
        minHeight: '80vh', background: '#050914', display: 'flex', flexDirection: 'column' }}
        onTouchStart={(e) => { touchRef.current = e.touches[0].clientX }}
        onTouchEnd={(e) => {
          if (touchRef.current == null) return
          const dx = e.changedTouches[0].clientX - touchRef.current
          if (Math.abs(dx) > 48) ir(dx < 0 ? 1 : -1)
          touchRef.current = null
        }}>
        <div style={{ display: 'flex', gap: 8, alignItems: 'center', padding: 10, flexWrap: 'wrap' }}>
          <button style={btn} onClick={() => setLibro(null)}>← Libros</button>
          <strong style={{ color: '#f8fafc', flex: 1, minWidth: 160 }}>{actual.titulo}</strong>
          <span style={{ color: '#94a3b8' }}>{pagina + 1} / {total} · {img.titulo}</span>
          <button style={btn} onClick={() => ir(-1)} disabled={pagina === 0}>‹ Anterior</button>
          <button style={btn} onClick={() => ir(1)} disabled={pagina >= total - 1}>Siguiente ›</button>
          <button style={btn} onClick={pantallaCompleta}>⛶ Pantalla completa</button>
        </div>
        <img src={BASE + img.archivo} alt={img.titulo}
          style={{ flex: 1, width: '100%', height: '100%', objectFit: 'contain', minHeight: 0 }}
          onClick={() => ir(1)} />
        <div style={{ display: 'flex', gap: 6, padding: 10, overflowX: 'auto' }}>
          {actual.imagenes.map((im, i) => (
            <img key={im.archivo} src={BASE + im.archivo} alt={im.titulo} title={im.titulo}
              onClick={() => setPagina(i)}
              style={{ width: 96, height: 54, objectFit: 'cover', borderRadius: 8, cursor: 'pointer',
                outline: i === pagina ? '3px solid #38bdf8' : '1px solid rgba(148,163,184,.35)' }} />
          ))}
        </div>
      </div>
    )
  }

  return (
    <div style={{ padding: 18, color: '#e2e8f0' }}>
      <h2 style={{ margin: '4px 0' }}>🎓 Centro de Capacitación</h2><p style={{ color: '#7dd3fc', marginTop: 0 }}>Módulos agentes+humanos · M1 Acceso · M2 DiscoveryWeb/baúl · M3 Móviles · M4 Herramientas · M5 RRHH · presentaciones, audios y videos</p>
      <p style={{ color: '#94a3b8', marginTop: 0 }}>
        Álbum de imágenes consultado en vivo desde GitHub
        (PabloArboledai/discoveryweb-presentaciones). Bocetos de diseño etiquetados, no evidencia.
      </p>
      {error && <p style={{ color: '#fda4af' }}>{error}</p>}
      {!libros.length && !error && <p style={{ color: '#94a3b8' }}>Consultando GitHub…</p>}
      <div style={{ display: 'grid', gap: 16,
        gridTemplateColumns: 'repeat(auto-fill,minmax(280px,1fr))' }}>
        {libros.map((l, i) => (
          <button key={l.slug} onClick={() => { setLibro(i); setPagina(0) }}
            style={{ textAlign: 'left', padding: 0, borderRadius: 16, overflow: 'hidden',
              cursor: 'pointer', border: '1px solid rgba(125,211,252,.35)',
              background: 'rgba(15,23,42,.85)', color: '#e2e8f0' }}>
            <img src={BASE + l.imagenes[0].archivo} alt={l.titulo}
              style={{ width: '100%', aspectRatio: '16/9', objectFit: 'cover', display: 'block' }} />
            <div style={{ padding: 14 }}>
              <strong style={{ fontSize: 17 }}>{l.titulo}</strong>
              <div style={{ color: '#94a3b8', fontSize: 14, marginTop: 4 }}>{l.subtitulo}</div>
              <div style={{ color: '#7dd3fc', fontSize: 13, marginTop: 8 }}>
                {l.imagenes.length} imágenes · abrir libro →
              </div>
            </div>
          </button>
        ))}
      </div>
    </div>
  )
}
