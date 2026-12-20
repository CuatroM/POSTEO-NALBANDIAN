"""Placas cuadradas 1080x1080 — Pisones y placas compactadoras FEMA: título, foto, precio y envío gratis por Credifin.
Precio = costo + 35 % + envío (10 %, mín. $20.000), redondeado a $500. Base: export 19/12.
"""
ID = "cuadrado-pisones-placas"
CARPETA = ""

PLACAS = [  # (sku, título, dato técnico)
    ("69510207#FEMA", "Pisón<br><em>EC80 4&nbsp;HP</em>", "Motor OHV 149&nbsp;cc · doble filtro de aire"),
    ("69510211#FEMA", "Pisón<br><em>GR7H 5,5&nbsp;HP</em>", "Motor GX160 · 12,7&nbsp;kN de impacto"),
    ("69510215#FEMA", "Pisón<br><em>F-66 Honda</em>", "Motor Honda GX100 · 12,7&nbsp;kN de impacto"),
    ("69510653#FEMA", "Placa compactadora<br><em>6,5&nbsp;HP</em>", "45&nbsp;kN · hasta 570&nbsp;m²/h · base de fundición"),
    ("69510684#FEMA", "Placa compactadora<br><em>13&nbsp;HP</em>", "Motor GX390 · 80&nbsp;x&nbsp;48,5&nbsp;cm · 45&nbsp;kN"),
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
.precio-c { font-family: "Titular"; font-weight: 900; font-size: 112px; line-height: .85; letter-spacing: -5px; color: var(--naranja); }
.envio-c { flex: none; background: var(--negro); color: #fff; font-family: "Titular"; font-weight: 900; font-size: 30px; line-height: 1.1;
  letter-spacing: 2px; padding: 16px 22px; text-align: center; }
.envio-c b { display: block; color: var(--naranja); font-size: 38px; letter-spacing: 1px; }
</style>"""


def placas(g):
    base = g.base()
    out = []
    for sku, titulo, dato in PLACAS:
        b = base[sku]
        if float(b["stock"] or 0) <= 0:
            print(f"  ATENCIÓN {sku}: sin stock")
        precio = g.precio_envio_gratis(b["costo"])
        img = g.foto(sku)
        cuerpo = (ESTILO
                  + f'<div class="tit-c">{titulo}</div>'
                  + f'<div class="colores">{dato}</div>'
                  + (f'<div class="foto-c"><img src="{img}"></div>' if img else '<div class="foto-c"></div>')
                  + f'<div class="pie-c"><div class="precio-c">{g.pesos(precio)}</div>'
                  + '<div class="envio-c">ENVÍO GRATIS<b>CREDIFIN</b></div></div>')
        out.append(g.marco(cuerpo, rubro="Compactación FEMA", tamano="1080x1080", clase="anuncio"))
    return out
