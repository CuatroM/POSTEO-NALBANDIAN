"""Historia — Servicio técnico de máquinas de construcción (una placa).
Collage con fotos reales de FEMA: eléctricas, a nafta, jardinería y construcción.
"""
ID = "historia-maquinas-construccion"
CARPETA = "2026-12-09-historia-maquinas-construccion"

COLLAGE = [  # máquinas de construcción (fotos reales FEMA)
    ("69510211#FEMA", "pisón canguro"),
    ("69510058#FEMA", "hormigonera"),
    ("69510412#FEMA", "alisadora de hormigón"),
    ("69380358#FEMA", "generador"),
    ("69366318#FEMA", "motobomba"),
    ("69370029#FEMA", "compresor"),
]

ESTILO = """<style>
.cuerpo.rep { top: 330px; bottom: 330px; }
.ic-rep svg { width: 96px; height: 96px; }
.tit-rep { font-family: "Titular"; font-weight: 900; font-size: 112px; line-height: .92; letter-spacing: -4px; margin-top: 26px; }
.tit-rep em { font-style: normal; color: var(--naranja); }
.multi { align-self: flex-start; background: var(--negro); color: #fff; font-family: "Texto"; font-weight: 700;
  font-size: 30px; letter-spacing: 1px; padding: 10px 20px; margin-top: 24px; }
.collage { flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: 1fr 1fr; gap: 14px 24px; margin-top: 30px; }
.collage div { min-height: 0; display: flex; align-items: center; justify-content: center; }
.collage img { max-width: 100%; max-height: 100%; object-fit: contain; }
.rubros { font-family: "Titular"; font-weight: 700; font-size: 36px; text-align: center; margin-top: 18px; }
.rubros b { color: var(--naranja); font-weight: 900; padding: 0 6px; }
.cont-rep { display: flex; align-items: center; gap: 18px; margin-top: 22px; border-top: 4px solid var(--negro); padding-top: 18px;
  font-family: "Titular"; font-weight: 700; font-size: 34px; }
.cont-rep svg { width: 56px; height: 56px; flex: none; }
.cont-rep b { color: var(--naranja); font-weight: 900; font-size: 44px; letter-spacing: -1px; }
</style>"""


def placas(g):
    fotos = "".join(f'<div><img src="{g.foto(sku)}"></div>' if g.foto(sku) else "<div></div>" for sku, _ in COLLAGE)
    cuerpo = (ESTILO
              + f'<div class="ic-rep">{g.svg("llave")}</div>'
              + '<div class="tit-rep">Reparamos tus<br><em>máquinas de<br>construcción</em></div>'
              + '<div class="multi">Servicio técnico multimarca</div>'
              + f'<div class="collage">{fotos}</div>'
              + '<div class="rubros">Pisones<b>·</b>Hormigoneras<b>·</b>Alisadoras<br>Generadores<b>·</b>Motobombas<b>·</b>Compresores</div>'
              + f'<div class="cont-rep">{g.svg("whatsapp")}<span>Consultanos por WhatsApp<br>'
              + '<b>3515478486 · 3541618395</b></span></div>')
    html = g.marco(cuerpo, pie="Tu obra no puede esperar.<br>Nosotros tampoco.", rubro="Construcción")
    return [html.replace('<div class="cuerpo">', '<div class="cuerpo rep">')]
