"""Historia — Super oferta de diciembre: compresor 69370029 (una sola placa).
Precio = costo BaseLinker + 35 % + envío (10 % del costo, mín. $20.000), redondeado hacia arriba a $500.
"""
ID = "historia-oferta-compresor"
CARPETA = ""  # se completa al aprobar

SKU = "69370029#FEMA"
MODELO = "Modelo Duca Pro · 220&nbsp;V · SKU 69370029"
DATOS = ["3&nbsp;HP", "Tanque de 180&nbsp;L", "2 cilindros en V"]  # caudal: a confirmar

ESTILO = """<style>
.cinta { margin: 0 calc(-1 * var(--margen)); background: var(--naranja); color: #fff; text-align: center;
  font-family: "Titular"; font-weight: 900; font-size: 48px; letter-spacing: 3px; padding: 18px 0; }
.titulo-of { font-family: "Titular"; font-weight: 900; font-size: 84px; line-height: .95; letter-spacing: -3px; margin-top: 24px; }
.titulo-of em { font-style: normal; color: var(--naranja); }
.modelo { font-family: "Titular"; font-weight: 700; font-size: 38px; margin-top: 12px; }
.datos-clave { font-weight: 600; font-size: 30px; color: var(--gris-texto); margin-top: 8px; }
.foto-of { flex: 1; min-height: 0; display: flex; align-items: center; justify-content: center; margin: 6px -40px 0; }
.foto-of img { max-width: 100%; max-height: 100%; object-fit: contain; }
.precio-of { font-family: "Titular"; font-weight: 900; font-size: 150px; line-height: .9; letter-spacing: -5px; color: var(--naranja); }
.envio-of { display: flex; align-items: center; gap: 16px; margin-top: 12px; }
.envio-of b { background: var(--negro); color: #fff; font-weight: 700; font-size: 30px; letter-spacing: 3px; padding: 10px 18px; }
.urgencia { font-family: "Titular"; font-weight: 900; font-size: 38px; margin-top: 14px; }
.contacto-of { display: flex; align-items: center; gap: 18px; margin-top: 14px; border-top: 4px solid var(--negro); padding-top: 14px;
  font-family: "Titular"; font-weight: 700; font-size: 34px; }
.contacto-of svg { width: 56px; height: 56px; flex: none; }
.contacto-of span b { color: var(--naranja); font-weight: 900; font-size: 44px; letter-spacing: -1px; }
.cuerpo.oferta { top: 320px; bottom: 325px; }
</style>"""


def placas(g):
    b = g.base()[SKU]
    if float(b["stock"] or 0) <= 0:
        print(f"  ATENCIÓN {SKU}: sin stock")
    precio = g.precio_envio_gratis(b["costo"])
    img = g.foto(SKU)
    cuerpo = (ESTILO
              + '<div class="cinta">SUPER OFERTA DE DICIEMBRE</div>'
              + '<div class="titulo-of">Compresor<br>para <em>tu taller</em></div>'
              + f'<div class="modelo">{MODELO}</div>'
              + f'<div class="datos-clave">{" · ".join(DATOS)}</div>'
              + (f'<div class="foto-of"><img src="{img}"></div>' if img else '<div class="foto-of"></div>')
              + f'<div class="precio-of">{g.pesos(precio)}</div>'
              + '<div class="envio-of"><b>CON ENVÍO GRATIS POR TRANSPORTE CREDIFIN</b></div>'
              + '<div class="urgencia">Solo en diciembre, hasta agotar stock.</div>'
              + f'<div class="contacto-of">{g.svg("whatsapp")}<span>Consultanos por WhatsApp<br>'
              + '<b>3515478486 · 3541618395</b></span></div>')
    html = g.marco(cuerpo, pie="6 meses de garantía y servicio técnico.", rubro="Compresores FEMA")
    return [html.replace('<div class="cuerpo">', '<div class="cuerpo oferta">')]
