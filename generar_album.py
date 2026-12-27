#!/usr/bin/env python3
"""Convierte las presentaciones .md de DiscoveryWeb a álbum de imágenes JPG 1920x1080.
Uso: python3 generar_album.py [carpeta_fuente_md]
Genera album/<modo>/00-portada.jpg + 01..09.jpg, manifest.json y copia fuente .md.
Bocetos de diseño etiquetados: NO evidencia. Evidencia = captura real + medición dos veces.
"""
import json, os, re, shutil, sys, textwrap
from PIL import Image, ImageDraw, ImageFont

SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/workspace/discoveryweb-presentaciones")
ROOT = os.path.dirname(os.path.abspath(__file__))
ALBUM = os.path.join(ROOT, "album")
W, H = 1920, 1080
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
MODOS = [
    ("01-moonlight", "Moonlight + Sunshine", (56, 189, 248)),
    ("02-vnc", "VNC completo y parecidos", (167, 139, 250)),
    ("03-screencast", "Screencast CDP + WebSocket", (52, 211, 153)),
    ("04-webrtc", "WebRTC audio + video", (251, 113, 133)),
    ("05-capsula", "Cápsula DiscoveryWeb", (251, 191, 36)),
    ("06-canales", "Canales y failover", (96, 165, 250)),
    ("07-atajos-vivo", "Atajos volumen Vivo", (45, 212, 191)),
    ("08-centro-capacitacion", "Centro de Capacitación", (244, 114, 182)),
]

def font(path, size): return ImageFont.truetype(path, size)

def clean(s):
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = s.replace("**", "").replace("`", "").replace("*", "")
    s = re.sub(r"[^\u0000-\u024F\u2013\u2014\u2018\u2019\u201C\u201D\u2026\u2192\u00B7]", "", s)  # fuera emojis
    return re.sub(r"\s+", " ", s).strip()

def bg(accent):
    img = Image.new("RGB", (W, H), (10, 14, 26))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):  # degradado vertical
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(10+14*t), int(14+16*t), int(26+30*t)))
    d.ellipse([W-620, -420, W+260, 460], fill=accent + (36,))
    d.ellipse([-340, H-380, 420, H+300], fill=accent + (26,))
    d.rectangle([0, 0, 18, H], fill=accent)
    return img, d

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def footer(d, accent, left, right):
    d.line([(90, H-92), (W-90, H-92)], fill=accent + (120,), width=2)
    d.text((90, H-72), left, font=font(REG, 26), fill=(148, 163, 184))
    tw = d.textlength(right, font=font(BOLD, 26))
    d.text((W-90-tw, H-72), right, font=font(BOLD, 26), fill=accent)

def render_cover(slug, titulo, accent, subtitulo, estado):
    img, d = bg(accent)
    d.text((110, 150), "DISCOVERYWEB · PRESENTACIONES", font=font(BOLD, 34), fill=accent)
    y = 250
    for line in wrap(d, titulo, font(BOLD, 104), W-320):
        d.text((110, y), line, font=font(BOLD, 104), fill=(248, 250, 252)); y += 122
    y += 24
    for line in wrap(d, subtitulo, font(REG, 44), W-360):
        d.text((110, y), line, font=font(REG, 44), fill=(203, 213, 225)); y += 58
    y += 36
    for line in wrap(d, "Estado: " + estado, font(REG, 34), W-360):
        d.text((110, y), line, font=font(REG, 34), fill=(148, 163, 184)); y += 46
    footer(d, accent, "Boceto de diseño — NO es evidencia · Evidencia: captura real + medición dos veces", slug.upper())
    return img

def render_slide(slug, titulo_modo, accent, num, total, titulo, bullets):
    img, d = bg(accent)
    d.text((110, 64), titulo_modo.upper(), font=font(BOLD, 30), fill=accent)
    y = 118
    for line in wrap(d, titulo, font(BOLD, 66), W-300):
        d.text((110, y), line, font=font(BOLD, 66), fill=(248, 250, 252)); y += 78
    y += 34
    # tamaño adaptativo según cantidad de texto
    total_chars = sum(len(b) for b in bullets)
    size = 40 if total_chars < 700 else 36 if total_chars < 1100 else 32
    f = font(REG, size); lh = int(size * 1.32)
    for b in bullets:
        lines = wrap(d, b, f, W-330)
        if y + lh*len(lines) > H-130:  # recorta con aviso, nunca desborda
            d.text((150, y), "… (detalle completo en fuente .md)", font=font(REG, 30), fill=(148,163,184)); break
        d.ellipse([112, y+14, 130, y+32], fill=accent)
        for line in lines:
            d.text((156, y), line, font=f, fill=(226, 232, 240)); y += lh
        y += 16
    footer(d, accent, "Boceto de diseño — NO es evidencia", f"{num} / {total}")
    return img

def parse(path):
    txt = open(path, encoding="utf-8").read()
    titulo = clean(re.search(r"^#\s+(.+)$", txt, re.M).group(1)).replace("— DiscoveryWeb", "").strip()
    sub = clean(re.search(r"^###\s+(.+)$", txt, re.M).group(1)) if re.search(r"^###\s+", txt, re.M) else ""
    m = re.search(r"Estado actual:\s*(.+)", txt)
    estado = clean(m.group(1)) if m else ""
    slides = []
    for part in re.split(r"^##\s+", txt, flags=re.M)[1:]:
        lines = [l.rstrip() for l in part.strip().splitlines()]
        stitle = clean(re.sub(r"^Diapositiva\s+\d+\s*·\s*", "", lines[0]))
        bullets = []
        for l in lines[1:]:
            l = l.strip()
            if not l or l == "---" or l.startswith("![") or l.startswith("*Boceto"):
                continue
            bullets.append(clean(re.sub(r"^[-*]\s+|^\d+\.\s+", "", l)))
        slides.append((stitle, [b for b in bullets if b]))
    return titulo, sub, estado, slides

def main():
    manifest = {"titulo": "DiscoveryWeb — Centro de Capacitación (Presentaciones)", "version": 2,
                "centro_capacitacion": {"audiencia": ["agentes","humanos"], "formatos": ["modulos","presentaciones","audios","videos"], "modulos": ["M1 Acceso total","M2 DiscoveryWeb y baul","M3 Moviles Vivo/Honor","M4 Herramientas skills/tools","M5 Equipo RRHH"]},
                "nota": "Bocetos de diseño etiquetados, no evidencia. Evidencia válida: captura real + medición dos veces.",
                "repo": "PabloArboledai/discoveryweb-presentaciones", "rama": "main", "libros": []}
    total_imgs = 0
    for slug, nombre, accent in MODOS:
        titulo, sub, estado, slides = parse(os.path.join(SRC, slug + ".md"))
        outdir = os.path.join(ALBUM, slug); os.makedirs(outdir, exist_ok=True)
        imgs = []
        render_cover(slug, titulo, accent, sub, estado).save(
            os.path.join(outdir, "00-portada.jpg"), quality=88, optimize=True)
        imgs.append({"archivo": f"album/{slug}/00-portada.jpg", "titulo": "Portada — " + titulo})
        for i, (stitle, bullets) in enumerate(slides, 1):
            fn = f"{i:02d}.jpg"
            render_slide(slug, titulo, accent, i, len(slides), stitle, bullets).save(
                os.path.join(outdir, fn), quality=88, optimize=True)
            imgs.append({"archivo": f"album/{slug}/{fn}", "titulo": stitle})
        total_imgs += len(imgs)
        manifest["libros"].append({"slug": slug, "titulo": titulo, "subtitulo": sub,
                                   "estado": estado, "imagenes": imgs})
        shutil.copy(os.path.join(SRC, slug + ".md"), os.path.join(ROOT, "fuente", slug + ".md"))
        print(slug, len(imgs), "imágenes")
    with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    print("TOTAL", total_imgs, "imágenes · manifest.json escrito")

if __name__ == "__main__":
    main()
