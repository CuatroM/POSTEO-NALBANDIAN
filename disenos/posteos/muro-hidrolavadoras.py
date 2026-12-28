"""Posteo de muro (4:5, 1080x1350) — Hidrolavadoras FEMA con stock, 4 en una placa.
Precio = costo BaseLinker + 50 % + envío (10 %, mín. $20.000), redondeado a $500. Base: export 26/12.
"""
ID = "muro-hidrolavadoras"
CARPETA = ""  # se completa al aprobar

PRODUCTOS = [  # (sku, modelo, dato)
    ("69377112#FEMA", "118 bar", "1400&nbsp;W · eléctrica"),
    ("69377117#FEMA", "110 bar", "6,5&nbsp;l/min · eléctrica"),
    ("69377126#FEMA", "160 bar", "2000&nbsp;W · eléctrica"),
    ("69377100#FEMA", "200 bar", "Motor 7&nbsp;HP · a nafta"),
]

ESTILO = """<style>
.anuncio .marca-h { top: 56px; }
.anuncio .marca-h .nombre { font-size: 36px; }
.anuncio .marca-h .rubro { font-size: 22px; }
.anuncio .cuerpo { top: 130px; bottom: 150px; }
.anuncio .pie-h { bottom: 44px; min-height: 84px; font-size: 32px; }
.tit-m { font-family: "Titular"; font-weight: 900; font-size: 92px; line-height: .92; letter-spacing: -3px; }
.tit-m em { font-style: normal; color: var(--naranja); }
.sub-m { display: flex; align-items: center; gap: 16px; margin-top: 16px; }
.sub-m b { background: var(--negro); color: #fff; font-family: "Titular"; font-weight: 900; font-size: 26px; letter-spacing: 2px; padding: 9px 16px; }
.sub-m span { font-weight: 600; font-size: 28px; color: var(--gris-texto); }
.grilla { flex: 1; min-height: 0; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 18px 36px; margin-top: 24px; }
.item { min-height: 0; display: flex; flex-direction: column; }
.item .f { flex: 1; min-height: 0; display: flex; align-items: center; justify-content: center; }
.item .f img { max-width: 100%; max-height: 100%; object-fit: contain; }
.item .mod { font-family: "Titular"; font-weight: 900; font-size: 40px; line-height: 1; margin-top: 6px; }
.item .dat { font-weight: 600; font-size: 22px; color: var(--gris-texto); margin-top: 4px; }
.item .pr { font-family: "Titular"; font-weight: 900; font-size: 58px; color: var(--naranja); letter-spacing: -2px; line-height: 1; margin-top: 6px; }
.cont-m { display: flex; align-items: center; gap: 14px; margin-top: 16px; border-top: 4px solid var(--negro); padding-top: 12px;
  font-family: "Titular"; font-weight: 700; font-size: 26px; }
.cont-m svg { width: 44px; height: 44px; flex: none; }
.cont-m b { color: var(--naranja); font-weight: 900; font-size: 34px; letter-spacing: -1px; }
</style>"""


def placas(g):
    base = g.base()
    items = ""
    for sku, mod, dato in PRODUCTOS:
        b = base[sku]
        if float(b["stock"] or 0) <= 0:
            print(f"  ATENCIÓN {sku}: sin stock")
        img = g.foto(sku)
        items += (f'<div class="item"><div class="f">{f"<img src={chr(34)}{img}{chr(34)}>" if img else ""}</div>'
                  f'<div class="mod">{mod}</div><div class="dat">{dato}</div>'
                  f'<div class="pr">{g.pesos(g.precio_envio_gratis(b["costo"]))}</div></div>')
    cuerpo = (ESTILO
              + '<div class="tit-m">Hidrolavadoras<br><em>FEMA</em></div>'
              + '<div class="sub-m"><b>ENVÍO GRATIS CREDIFIN</b><span>Hasta 6 cuotas con Mercado Pago</span></div>'
              + f'<div class="grilla">{items}</div>'
              + f'<div class="cont-m">{g.svg("whatsapp")}<span>Consultanos por WhatsApp<br>'
              + '<b>3515478486 · 3541618395</b></span></div>')
    return [g.marco(cuerpo, pie="6 meses de garantía y servicio técnico.", rubro="Limpieza a presión",
                    tamano="1080x1350", clase="anuncio")]
