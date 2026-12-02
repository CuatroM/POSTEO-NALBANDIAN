"""Historia — Reparación de máquinas de construcción, servicio técnico multimarca (una placa).
Collage con fotos reales de FEMA: eléctricas, a nafta, jardinería y construcción.
"""
ID = "historia-reparacion-multimarca"
CARPETA = ""  # se completa al aprobar

COLLAGE = [  # (sku de la foto, rubro — solo referencia)
    ("69510211#FEMA", "construcción: pisón"),
    ("69380358#FEMA", "a nafta: generador"),
    ("69372106#FEMA", "jardinería: desmalezadora Stiga SB 520 D"),
    ("69366641#FEMA", "a nafta: motosierra"),
    ("69382306#FEMA", "jardinería: cortacésped Ariens"),
    ("69510065#FEMA", "construcción / eléctrica: hormigonera"),
]

ESTILO = """<style>
.cuerpo.rep { top: 330px; bottom: 330px; }
.ic-rep svg { width: 96px; height: 96px; }
.tit-rep { font-family: "Titular"; font-weight: 900; font-size: 128px; line-height: .92; letter-spacing: -5px; margin-top: 26px; }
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
              + '<div class="tit-rep">Servicio técnico<br><em>multimarca</em></div>'
              + '<div class="multi">Reparación de máquinas de construcción y jardinería</div>'
              + f'<div class="collage">{fotos}</div>'
              + '<div class="rubros">Eléctricas<b>·</b>A nafta<b>·</b>Jardinería<b>·</b>Construcción</div>'
              + f'<div class="cont-rep">{g.svg("whatsapp")}<span>Consultanos por WhatsApp<br>'
              + '<b>3515478486 · 3541618395</b></span></div>')
    html = g.marco(cuerpo, pie="Tu obra no puede esperar.<br>Nosotros tampoco.", rubro="Reparaciones")
    return [html.replace('<div class="cuerpo">', '<div class="cuerpo rep">')]
