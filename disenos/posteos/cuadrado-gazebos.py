"""Placas cuadradas 1080x1080 — Gazebos FEMA: título, foto, precio y envío gratis por Credifin.
Precio = costo + 35 % + envío (10 %, mín. $20.000), redondeado a $500. Base: export 19/12.
"""
ID = "cuadrado-gazebos"
CARPETA = ""

PLACAS = [  # (sku de la foto/precio, título)
    ("9950048#FEMA", "Gazebo 3x3<br><em>de acero</em>"),
    ("9950054#FEMA", "Gazebo 3x3<br><em>con 3 laterales</em>"),
    ("9950056#FEMA", "Gazebo 3x3<br><em>de aluminio</em>"),
]

ESTILO = """<style>
.anuncio .marca-h { top: 56px; }
.anuncio .marca-h .nombre { font-size: 36px; }
.anuncio .marca-h .rubro { font-size: 22px; }
.anuncio .cuerpo { top: 130px; bottom: 60px; }
.tit-c { font-family: "Titular"; font-weight: 900; font-size: 88px; line-height: .92; letter-spacing: -3px; }
.tit-c em { font-style: normal; color: var(--naranja); }
.colores { font-weight: 600; font-size: 30px; color: var(--gris-texto); margin-top: 10px; }
.foto-c { flex: 1; min-height: 0; display: flex; align-items: center; justify-content: center; margin: 14px 0 10px; }
.foto-c img { max-width: 100%; max-height: 100%; object-fit: contain; }
.pie-c { display: flex; align-items: flex-end; justify-content: space-between; gap: 20px; }
.precio-c { font-family: "Titular"; font-weight: 900; font-size: 132px; line-height: .85; letter-spacing: -5px; color: var(--naranja); }
.envio-c { background: var(--negro); color: #fff; font-family: "Titular"; font-weight: 900; font-size: 30px; line-height: 1.1;
  letter-spacing: 2px; padding: 16px 22px; text-align: center; }
.envio-c b { display: block; color: var(--naranja); font-size: 38px; letter-spacing: 1px; }
</style>"""


def placas(g):
    base = g.base()
    out = []
    for sku, titulo in PLACAS:
        b = base[sku]
        if float(b["stock"] or 0) <= 0:
            print(f"  ATENCIÓN {sku}: sin stock")
        precio = g.precio_envio_gratis(b["costo"])
        img = g.foto(sku)
        cuerpo = (ESTILO
                  + f'<div class="tit-c">{titulo}</div>'
                  + '<div class="colores">Disponible en azul o verde</div>'
                  + (f'<div class="foto-c"><img src="{img}"></div>' if img else '<div class="foto-c"></div>')
                  + f'<div class="pie-c"><div class="precio-c">{g.pesos(precio)}</div>'
                  + '<div class="envio-c">ENVÍO GRATIS<b>CREDIFIN</b></div></div>')
        out.append(g.marco(cuerpo, rubro="Verano FEMA", tamano="1080x1080", clase="anuncio"))
    return out
