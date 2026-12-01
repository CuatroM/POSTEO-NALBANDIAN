"""Historia — Servicio técnico para herramientas de construcción (una placa).
Fotos reales de FEMA: pisón canguro, generador y hormigonera (máquina eléctrica).
"""
ID = "historia-servicio-tecnico"
CARPETA = ""  # se completa al aprobar

EQUIPOS = [  # (sku de la foto, nombre — solo de referencia, no se muestra)
    ("69510211#FEMA", "Pisón canguro"),
    ("69380358#FEMA", "Generador"),
    ("69510048#FEMA", "Hormigonera 120 L"),
    ("06011B60H0-000#FEMA", "Taladro percutor"),  # foto pendiente
]

ESTILO = """<style>
.cuerpo.servicio { top: 330px; bottom: 330px; }
.etq-serv { align-self: flex-start; display: flex; align-items: center; gap: 16px; background: var(--negro); color: #fff;
  font-family: "Titular"; font-weight: 900; font-size: 34px; letter-spacing: 5px; padding: 0; background: none; }
.etq-serv svg { width: 96px !important; height: 96px !important; }
.etq-serv svg { width: 58px; height: 58px; }
.tit-serv { font-family: "Titular"; font-weight: 900; font-size: 92px; line-height: .95; letter-spacing: -3px; margin-top: 30px; }
.tit-serv em { font-style: normal; color: var(--naranja); }
.sub-serv { font-weight: 600; font-size: 38px; line-height: 1.25; color: var(--gris-texto); margin-top: 22px; }
.equipos { flex: 1; min-height: 0; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 20px 30px; margin-top: 30px; }
.equipo { min-height: 0; display: flex; flex-direction: column; }
.equipo .f { flex: 1; min-height: 0; display: flex; align-items: center; justify-content: center; padding: 6px; }
.equipo .f img { max-width: 100%; max-height: 100%; object-fit: contain; }
.equipo .n { background: var(--naranja); color: #fff; font-family: "Titular"; font-weight: 900; font-size: 34px; line-height: 1.05;
  text-align: center; padding: 16px 6px; min-height: 108px; display: flex; align-items: center; justify-content: center; }
.frase-serv { font-family: "Titular"; font-weight: 900; font-size: 50px; line-height: 1.08; margin-top: 30px; }
.frase-serv em { font-style: normal; color: var(--naranja); }
.cont-serv { display: flex; align-items: center; gap: 18px; margin-top: 22px; border-top: 4px solid var(--negro); padding-top: 18px;
  font-family: "Titular"; font-weight: 700; font-size: 34px; }
.cont-serv svg { width: 56px; height: 56px; flex: none; }
.cont-serv b { color: var(--naranja); font-weight: 900; font-size: 44px; letter-spacing: -1px; }
</style>"""


def placas(g):
    tarjetas = ""
    for sku, nombre in EQUIPOS:
        img = g.foto(sku)
        tarjetas += (f'<div class="equipo"><div class="f">'
                     f'{f"<img src={chr(34)}{img}{chr(34)}>" if img else "<div class=pendiente>FOTO<br>PENDIENTE</div>"}'
                     '</div></div>')
    cuerpo = (ESTILO
              + f'<div class="etq-serv">{g.svg("llave")}</div>'
              + '<div class="tit-serv">Servicio técnico para<br><em>herramientas de<br>construcción</em></div>'
              + '<div class="sub-serv">Reparamos y ponemos a punto tus equipos<br>para que tu obra no se detenga.</div>'
              + f'<div class="equipos">{tarjetas}</div>'
              + '<div class="frase-serv">Tu obra no puede esperar.<br><em>Nosotros tampoco.</em></div>'
              + f'<div class="cont-serv">{g.svg("whatsapp")}<span>Consultanos por WhatsApp<br>'
              + '<b>3515478486 · 3541618395</b></span></div>')
    html = g.marco(cuerpo, pie="Servicio técnico especializado en equipos FEMA - GAMMA.", rubro="FEMA · GAMMA")
    return [html.replace('<div class="cuerpo">', '<div class="cuerpo servicio">')]
