"""
Arma las historias de Alexis Nalbandian como HTML (estilo fijo en historia.css) y las pasa a JPG 1080x1920.

Uso: python3 disenos/generar.py disenos/posteos/historia-robots.py
     -> disenos/salida/<ID>/placa-N.html y NN.jpg
     -> si el archivo define CARPETA, copia los JPG a posts/<CARPETA>/ listos para publicar.

Regla de precio (todas las piezas con envío gratis, salvo que se cambie):
  precio = costo BaseLinker + 35 % + envío, con envío = 10 % del costo (mínimo $20.000),
  redondeado hacia arriba al múltiplo de $500.
"""
import csv
import html
import importlib.util
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
PRODUCTOS = AQUI / "productos"
BASE = RAIZ / "datos" / "productos_fema.csv"


def e(t):
    return html.escape(str(t))


# ---------- Precios ----------
def redondear(precio, paso=500):
    """Redondea hacia arriba al múltiplo de $500 (p. ej. $843.315 -> $843.500)."""
    import math
    return int(math.ceil(precio / paso) * paso)


def precio_envio_gratis(costo, margen=0.35, envio_pct=0.10, envio_min=20000):
    costo = float(costo)
    return redondear(costo * (1 + margen) + max(costo * envio_pct, envio_min))


def pesos(n):
    return "$" + f"{int(round(n)):,}".replace(",", ".")


# ---------- Base de productos (SINCRO PRODUCTOS FEMA BASE) ----------
def base():
    if not BASE.exists():
        return {}
    with BASE.open(encoding="utf-8-sig") as fh:
        return {f["sku"]: f for f in csv.DictReader(fh, delimiter=";")}


RECORTES = AQUI / "salida" / "_recortes"


def _recortar(p):
    """Copia de la foto sin el margen blanco/transparente, para que el producto ocupe la caja."""
    from PIL import Image, ImageChops
    RECORTES.mkdir(parents=True, exist_ok=True)
    out = RECORTES / (p.stem + ".png")
    if out.exists() and out.stat().st_mtime >= p.stat().st_mtime:
        return out
    Image.MAX_IMAGE_PIXELS = None
    im = Image.open(p)
    im.thumbnail((2000, 2000))
    im = im.convert("RGBA")
    fondo = Image.new("RGBA", im.size, (255, 255, 255, 255))
    plano = Image.alpha_composite(fondo, im).convert("RGB")
    dif = ImageChops.difference(plano, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    caja = dif.point(lambda v: 255 if v > 18 else 0).getbbox()
    if caja:
        m = 8
        caja = (max(caja[0] - m, 0), max(caja[1] - m, 0), min(caja[2] + m, im.width), min(caja[3] + m, im.height))
        plano = plano.crop(caja)
    # fondos casi blancos (grisáceos de foto web) -> blanco puro
    plano = plano.point(lambda v: 255 if v >= 232 else v)
    plano.save(out)
    return out


def foto(sku):
    for n in (sku, sku.split("#")[0]):
        for ext in ("png", "jpg", "jpeg", "webp"):
            p = PRODUCTOS / f"{n}.{ext}"
            if p.exists():
                return f"../_recortes/{_recortar(p).name}"
    return None


# ---------- Piezas ----------
ICONOS = {
    "cortacesped": '<path d="M14 66h72l-8-24H30Z" fill="#111"/><circle cx="30" cy="72" r="10" fill="#FF6B00"/><circle cx="72" cy="72" r="10" fill="#FF6B00"/><path d="M40 42l6-12h18l4 12" fill="none" stroke="#111" stroke-width="6"/><path d="M6 92l6-10 6 10 6-10 6 10 6-10 6 10 6-10 6 10 6-10 6 10 6-10 6 10 6-10 6 10" fill="none" stroke="#FF6B00" stroke-width="5"/>',
    "aspiradora": '<circle cx="50" cy="50" r="40" fill="#111"/><circle cx="50" cy="50" r="28" fill="none" stroke="#fff" stroke-width="4"/><circle cx="50" cy="30" r="7" fill="#FF6B00"/><path d="M14 66a40 40 0 0 0 72 0" fill="none" stroke="#FF6B00" stroke-width="7"/>',
    "pileta": '<rect x="22" y="18" width="56" height="44" rx="10" fill="#111"/><rect x="32" y="28" width="36" height="10" rx="5" fill="#FF6B00"/><path d="M6 76q11-10 22 0t22 0 22 0 22 0" fill="none" stroke="#FF6B00" stroke-width="6"/><path d="M6 92q11-10 22 0t22 0 22 0 22 0" fill="none" stroke="#111" stroke-width="6"/>',
    "conservadora": '<rect x="14" y="34" width="72" height="50" rx="8" fill="#111"/><rect x="10" y="26" width="80" height="14" rx="5" fill="#FF6B00"/><path d="M34 26V16h32v10" fill="none" stroke="#111" stroke-width="7"/><rect x="40" y="52" width="20" height="8" rx="4" fill="#fff"/>',
    "reposera": '<path d="M22 22l22 46h40" fill="none" stroke="#111" stroke-width="8" stroke-linecap="round"/><path d="M30 38l30 30" fill="none" stroke="#FF6B00" stroke-width="10" stroke-linecap="round"/><path d="M44 68l-14 22M76 68l10 22M60 68l-8 22" stroke="#111" stroke-width="6" stroke-linecap="round"/>',
    "energia": '<rect x="18" y="22" width="64" height="64" rx="10" fill="#111"/><rect x="34" y="12" width="32" height="12" rx="4" fill="#111"/><path d="M54 30L38 58h12l-4 20 18-30H52l4-18Z" fill="#FF6B00"/>',
    "asado": '<path d="M10 44h80a40 40 0 0 1-80 0Z" fill="#111"/><path d="M18 44h64" stroke="#FF6B00" stroke-width="6"/><path d="M34 84l-8 12M66 84l8 12" stroke="#111" stroke-width="6" stroke-linecap="round"/><path d="M36 34q-6-10 2-18M50 34q-6-10 2-18M64 34q-6-10 2-18" fill="none" stroke="#FF6B00" stroke-width="5" stroke-linecap="round"/>',
    "llave": '<circle cx="50" cy="50" r="46" fill="#FF6B00"/><path d="M62 22a16 16 0 0 0-18 21L24 63a6 6 0 0 0 8 8l20-20a16 16 0 0 0 21-18l-9 9-8-2-2-8Z" fill="#fff"/>',
    "sol": '<circle cx="50" cy="50" r="20" fill="#FF6B00"/><g stroke="#FF6B00" stroke-width="7" stroke-linecap="round"><path d="M50 8v12M50 80v12M8 50h12M80 50h12M20 20l9 9M71 71l9 9M80 20l-9 9M29 71l-9 9"/></g>',
    "whatsapp": '<path d="M50 6a43 43 0 0 0-37 65L6 94l24-6A43 43 0 1 0 50 6Z" fill="#FF6B00"/><path d="M36 30c-3 0-7 4-7 10 0 12 16 30 32 30 6 0 10-4 10-7l-1-4-10-5-5 5c-6-2-12-8-14-14l5-5-5-10Z" fill="#fff"/>',
}


def svg(nombre):
    return f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">{ICONOS[nombre]}</svg>'


def iconos(items):
    return '<div class="iconos">' + "".join(
        f'<div class="icono"><div class="circulo">{svg(i)}</div><span>{t}</span></div>' for i, t in items) + "</div>"


def tarjeta(p):
    """p: dict con sku, nombre, detalle (opcional), costo (o precio fijo)."""
    img = foto(p["sku"])
    precio = None if p.get("precio_pendiente") else (p.get("precio") or precio_envio_gratis(p["costo"]))
    return (f'<div class="producto"><div class="foto">{f"<img src={chr(34)}{img}{chr(34)}>" if img else "<div class=pendiente>FOTO<br>PENDIENTE</div>"}</div>'
            f'<div class="datos"><div class="nombre">{p["nombre"]}</div>'
            + (f'<div class="detalle">{p["detalle"]}</div>' if p.get("detalle") else "")
            + (f'<div class="sku">SKU {e(p["sku"].split("#")[0])}</div>' if p.get("mostrar_sku") else "")
            + (f'<div class="precio">{pesos(precio)}</div>' if precio else '<div class="precio pend">PRECIO A CONFIRMAR</div>')
            + f'<div class="envio">{p.get("envio", "ENVÍO GRATIS")}</div></div></div>')


def productos(lista):
    return f'<div class="productos{" uno" if len(lista) == 1 else ""}">' + "".join(tarjeta(p) for p in lista) + "</div>"


import random


def graffiti(semilla=1):
    """Marcas de spray en gris claro: trazos difuminados, chorreaduras y salpicaduras en los bordes."""
    r = random.Random(semilla)
    g = ['<svg class="graffiti" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">'
         '<defs><filter id="spray" x="-20%" y="-20%" width="140%" height="140%">'
         '<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" result="r"/>'
         '<feDisplacementMap in="SourceGraphic" in2="r" scale="14"/><feGaussianBlur stdDeviation="2.2"/></filter>'
         '<filter id="niebla"><feGaussianBlur stdDeviation="18"/></filter></defs>']
    # zonas: esquinas y bordes, lejos del centro del texto
    zonas = [(80, 330, 1000, 520), (40, 1150, 520, 1700), (640, 1380, 1060, 1760), (700, 120, 1060, 360)]
    for k, (x0, y0, x1, y1) in enumerate(r.sample(zonas, 3)):
        cx, cy = r.uniform(x0, x1), r.uniform(y0, y1)
        g.append(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{r.uniform(120, 220):.0f}" ry="{r.uniform(50, 110):.0f}" '
                 f'fill="#D9D9D9" opacity=".35" filter="url(#niebla)"/>')
        # trazo tipo tag
        pts = [(cx + r.uniform(-260, 260), cy + r.uniform(-90, 90)) for _ in range(4)]
        d = f"M{pts[0][0]:.0f} {pts[0][1]:.0f} C" + " ".join(f"{x:.0f} {y:.0f}" for x, y in pts[1:])
        g.append(f'<path d="{d}" fill="none" stroke="#CFCFCF" stroke-width="{r.uniform(22, 38):.0f}" '
                 f'stroke-linecap="round" opacity=".45" filter="url(#spray)"/>')
        # chorreaduras
        for _ in range(r.randint(2, 4)):
            x = r.uniform(min(p[0] for p in pts), max(p[0] for p in pts))
            y = cy + r.uniform(-20, 40)
            largo = r.uniform(60, 180)
            g.append(f'<path d="M{x:.0f} {y:.0f} v{largo:.0f}" stroke="#CFCFCF" stroke-width="{r.uniform(5, 9):.0f}" '
                     f'stroke-linecap="round" opacity=".45"/><circle cx="{x:.0f}" cy="{y + largo:.0f}" r="7" fill="#CFCFCF" opacity=".45"/>')
        # salpicaduras
        for _ in range(r.randint(25, 45)):
            g.append(f'<circle cx="{cx + r.gauss(0, 150):.0f}" cy="{cy + r.gauss(0, 90):.0f}" '
                     f'r="{r.uniform(1.5, 6):.1f}" fill="#C8C8C8" opacity="{r.uniform(.25, .55):.2f}"/>')
    g.append("</svg>")
    return "".join(g)


def marco(cuerpo, pie="", fondo="", rubro="Robots FEMA", semilla=1, tamano="1080x1920", clase=""):
    pie_html = f'<div class="pie-h"><i></i><span>{pie}</span></div>' if pie else ""
    return f'''<!doctype html><html><head><meta charset="utf-8"><meta name="tamano" content="{tamano}">
<link rel="stylesheet" href="../../historia.css">
<style>html, body, .historia {{ width: {tamano.split("x")[0]}px; height: {tamano.split("x")[1]}px; }}</style></head>
<body><div class="historia {fondo} {clase}">
<div class="marca-h"><div class="nombre">ALEXIS <b>NALBANDIAN</b></div><div class="rubro">{e(rubro)}</div></div>
<div class="cuerpo{"" if pie else " sin-pie"}">{cuerpo}</div>
{pie_html}
</div></body></html>'''


# ---------- Render ----------
def render(carpeta):
    from playwright.sync_api import sync_playwright
    salidas = []
    with sync_playwright() as pw:
        try:
            nav = pw.chromium.launch()
        except Exception:  # noqa: BLE001
            nav = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        import re as _re
        for f in sorted(carpeta.glob("placa-*.html"), key=lambda x: int(x.stem.split("-")[1])):
            m = _re.search(r'name="tamano" content="(\d+)x(\d+)"', f.read_text(encoding="utf-8"))
            w, h = (int(m.group(1)), int(m.group(2))) if m else (1080, 1920)
            pag = nav.new_page(viewport={"width": w, "height": h})
            pag.goto(f.as_uri())
            pag.evaluate("document.fonts.ready")
            pag.wait_for_timeout(200)
            out = carpeta / f"{int(f.stem.split('-')[1]):02d}.jpg"
            pag.screenshot(path=str(out), type="jpeg", quality=92)
            pag.close()
            salidas.append(out)
        nav.close()
    return salidas


def generar(modulo):
    spec = importlib.util.spec_from_file_location("pieza", modulo)
    pieza = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pieza)
    salida = AQUI / "salida" / pieza.ID
    if salida.exists():
        shutil.rmtree(salida)
    salida.mkdir(parents=True)
    for i, pagina in enumerate(pieza.placas(sys.modules[__name__]), 1):
        (salida / f"placa-{i}.html").write_text(pagina, encoding="utf-8")
    jpgs = render(salida)
    import os
    destino = "" if os.environ.get("SIN_COPIAR") else getattr(pieza, "CARPETA", "")
    if destino:
        d = RAIZ / "posts" / destino
        d.mkdir(parents=True, exist_ok=True)
        for j in jpgs:
            shutil.copy(j, d / j.name)
        print(f"Copiadas {len(jpgs)} historias a posts/{destino}")
    print(salida)


if __name__ == "__main__":
    generar(sys.argv[1])
