# Integración — sección Presentaciones en DiscoveryWeb (barra izquierda)

Sistema: el álbum vive en GitHub (`PabloArboledai/discoveryweb-presentaciones`, público,
sin secretos) y DiscoveryWeb lo consulta en vivo. Publicar imágenes nuevas = push al repo;
la sección las muestra sin redesplegar la app.

## Archivos en ASUS (projects/global-theme)

1. `src/components/PresentacionesSection.jsx` — copia de `PresentacionesSection.jsx` de este repo.
   Lee `https://raw.githubusercontent.com/PabloArboledai/discoveryweb-presentaciones/main/manifest.json`,
   rejilla de libros, visor pantalla completa (botón ⛶ / tecla F), ←/→/Espacio/Esc,
   deslizar touch, miniaturas y precarga de la siguiente imagen.
2. `src/components/Sidebar.jsx` — ítem en la lista principal de la barra izquierda:
   `{ id: 'presentaciones', label: 'Presentaciones', icon: Images }`
   (importar `Images` de `lucide-react`).
3. `src/App.jsx` — carga diferida y caso en el switch de vistas:
   `const PresentacionesSection = lazy(() => import('./components/PresentacionesSection'))`
   `case 'presentaciones': return <PresentacionesSection />;`
   La vista queda enlazable como `?view=presentaciones`.

## Despliegue y verificación

- Respaldo previo de `Sidebar.jsx` y `App.jsx` con sufijo `.bak-presentaciones-<fecha>`.
- Build + deploy con los scripts existentes de ASUS (`build-mapa2.ps1`, `deploy-mapa.ps1`).
- Verificar: sitio público HTTP 200 dos veces y `manifest.json` + una imagen del álbum
  HTTP 200 desde raw.githubusercontent.com. La prueba visual final es captura real de
  Ricardo en su dispositivo, no un boceto.

## Actualizar libros

```bash
python3 generar_album.py            # .md -> album/*.jpg + manifest.json
python3 herramientas/publicar_github.py   # push por Git Data API
```
