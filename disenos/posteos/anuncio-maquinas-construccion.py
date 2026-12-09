"""Anuncios de Instagram — Servicio técnico de máquinas de construcción.
Mismo diseño que la historia (historia-maquinas-construccion.py) en 4:5 (1080x1350) y 1:1 (1080x1080).
"""
ID = "anuncio-maquinas-construccion"
CARPETA = ""  # anuncios: se suben a mano al Administrador de anuncios

COLLAGE = ["69510211#FEMA", "69510058#FEMA", "69510412#FEMA", "69380358#FEMA", "69366318#FEMA", "69370029#FEMA"]

ESTILO = """<style>
.anuncio .marca-h { top: 56px; }
.anuncio .marca-h .nombre { font-size: 36px; }
.anuncio .marca-h .rubro { font-size: 22px; }
.anuncio .pie-h { bottom: 44px; min-height: 84px; font-size: 34px; }
.anuncio .cuerpo { top: 140px; bottom: 150px; }
.ic svg { width: 78px; height: 78px; }
.tit { font-family: "Titular"; font-weight: 900; line-height: .92; letter-spacing: -3px; }
.tit em { font-style: normal; color: var(--naranja); }
.multi { align-self: flex-start; background: var(--negro); color: #fff; font-weight: 700; letter-spacing: 1px; }
.collage { flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: 1fr 1fr; gap: 12px 22px; }
.collage div { min-height: 0; display: flex; align-items: center; justify-content: center; }
.collage img { max-width: 100%; max-height: 100%; object-fit: contain; }
.rubros { font-family: "Titular"; font-weight: 700; text-align: center; }
.rubros b { color: var(--naranja); font-weight: 900; padding: 0 5px; }
.cont { display: flex; align-items: center; gap: 16px; border-top: 4px solid var(--negro); font-family: "Titular"; font-weight: 700; }
.cont svg { flex: none; }
.cont b { color: var(--naranja); font-weight: 900; letter-spacing: -1px; }

/* 4:5 */
.v45 .ic { margin-top: 0; }
.v45 .tit { font-size: 92px; margin-top: 16px; }
.v45 .multi { font-size: 28px; padding: 9px 18px; margin-top: 18px; }
.v45 .collage { margin-top: 22px; }
.v45 .rubros { font-size: 28px; line-height: 1.25; margin-top: 8px; }
.v45 .cont { margin-top: 14px; padding-top: 12px; font-size: 28px; }
.v45 .cont svg { width: 48px; height: 48px; }
.v45 .cont b { font-size: 38px; }

/* 1:1: texto a la izquierda, collage a la derecha */
.c11 .cuerpo { flex-direction: row; gap: 34px; top: 130px; bottom: 150px; }
.c11 .izq { flex: 0 0 52%; display: flex; flex-direction: column; }
.c11 .der { flex: 1; display: flex; flex-direction: column; min-height: 0; }
.c11 .collage { grid-template-columns: 1fr 1fr; grid-template-rows: repeat(3, 1fr); gap: 10px 16px; }
.c11 .ic svg { width: 66px; height: 66px; }
.c11 .tit { font-size: 58px; margin-top: 14px; letter-spacing: -2px; }
.c11 .multi { font-size: 24px; padding: 8px 14px; margin-top: 16px; }
.c11 .rubros { font-size: 26px; text-align: left; margin-top: 18px; line-height: 1.35; }
.c11 .cont { margin-top: auto; padding-top: 12px; font-size: 24px; }
.c11 .cont svg { width: 44px; height: 44px; }
.c11 .cont b { font-size: 32px; }
</style>"""

TIT = '<div class="tit">Reparamos tus<br><em>máquinas de<br>construcción</em></div>'
MULTI = '<div class="multi">Servicio técnico multimarca</div>'
CONT = ('<div class="cont">{wa}<span>Consultanos por WhatsApp<br>'
        '<b>3515478486 · 3541618395</b></span></div>')
PIE = "Tu obra no puede esperar. Nosotros tampoco."


def placas(g):
    fotos = "".join(f'<div><img src="{g.foto(s)}"></div>' for s in COLLAGE)
    cont = CONT.format(wa=g.svg("whatsapp"))
    ic = f'<div class="ic">{g.svg("llave")}</div>'

    v45 = g.marco(ESTILO + ic + TIT + MULTI + f'<div class="collage">{fotos}</div>'
                  + '<div class="rubros">Pisones<b>·</b>Hormigoneras<b>·</b>Alisadoras<br>'
                  'Generadores<b>·</b>Motobombas<b>·</b>Compresores</div>' + cont,
                  pie=PIE, rubro="Construcción", tamano="1080x1350", clase="anuncio v45")

    cont11 = cont.replace("3515478486 · 3541618395", "3515478486<br>3541618395")
    c11 = g.marco(ESTILO + '<div class="izq">' + ic + TIT + MULTI
                  + '<div class="rubros">Pisones · Hormigoneras<br>Alisadoras · Generadores<br>Motobombas · Compresores</div>'
                  + cont11 + '</div>'
                  + f'<div class="der"><div class="collage">{fotos}</div></div>',
                  pie=PIE, rubro="Construcción", tamano="1080x1080", clase="anuncio c11")
    return [v45, c11]
