"""Placa de saludo — ¡Feliz 2027! (historia 9:16 y feed 4:5). Sin productos: el texto manda."""
ID = "historias-feliz-2027"
CARPETA = "2026-12-31-historia-feliz-2027"

WEB = ""  # web oficial: pendiente; vacía no se muestra

BRINDIS = '''<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg" fill="none" stroke-linecap="round" stroke-linejoin="round">
<g stroke="#111" stroke-width="7">
 <path d="M62 62 L96 74 L86 112 Q80 128 64 124 Q48 118 52 102 Z"/><path d="M70 125 L60 160"/><path d="M44 158 L76 164"/>
 <path d="M138 62 L104 74 L114 112 Q120 128 136 124 Q152 118 148 102 Z"/><path d="M130 125 L140 160"/><path d="M124 164 L156 158"/>
</g>
<path d="M56 96 L92 106 L86 112 Q80 124 66 120 Q54 116 55 102 Z" fill="#FF6B00"/>
<path d="M144 96 L108 106 L114 112 Q120 124 134 120 Q146 116 145 102 Z" fill="#FF6B00"/>
<g stroke="#FF6B00" stroke-width="7"><path d="M100 20 V42"/><path d="M74 30 L84 48"/><path d="M126 30 L116 48"/></g>
</svg>'''

def chispa(x, y, t, c):
    return (f'<svg class="ch" style="left:{x}px;top:{y}px;width:{t}px;height:{t}px" viewBox="0 0 100 100">'
            f'<path d="M50 0 Q56 44 100 50 Q56 56 50 100 Q44 56 0 50 Q44 44 50 0Z" fill="{c}"/></svg>')

ESTILO = """<style>
.ch { position: absolute; z-index: 0; }
.cuerpo.fiesta { justify-content: center; }
.brindis { width: 230px; height: 230px; }
.tit { font-family: "Titular"; font-weight: 900; font-size: 150px; line-height: .9; letter-spacing: -5px; margin-top: 20px; }
.tit em { font-style: normal; color: var(--naranja); font-size: 250px; letter-spacing: -10px; display: block; }
.sub { font-weight: 600; font-size: 50px; line-height: 1.25; color: var(--gris-texto); margin-top: 40px; }
.sub b { color: var(--negro); }
.cierre { font-family: "Titular"; font-weight: 900; font-size: 66px; line-height: 1.08; margin-top: 50px; }
.cierre em { font-style: normal; color: var(--naranja); }
.web { position: absolute; left: var(--margen); bottom: 140px; font-weight: 700; font-size: 32px; letter-spacing: 1px; z-index: 1; }
.anuncio .brindis { width: 120px; height: 120px; }
.anuncio .tit { font-size: 96px; margin-top: 4px; letter-spacing: -3px; }
.anuncio .tit em { font-size: 160px; letter-spacing: -7px; }
.anuncio .sub { font-size: 36px; margin-top: 18px; }
.anuncio .cierre { font-size: 46px; margin-top: 20px; }
.anuncio .web { bottom: 34px; font-size: 26px; }
</style>"""

def placas(g):
    def pieza(tamano, clase, chispas):
        cuerpo = (ESTILO + "".join(chispa(*c) for c in chispas)
                  + f'<div class="brindis">{BRINDIS}</div>'
                  + '<div class="tit">¡Feliz<em>2027!</em></div>'
                  + '<div class="sub">Gracias por elegirnos y confiar<br>en <b>nuestros equipos<br>y servicio técnico.</b></div>'
                  + '<div class="cierre">Que el próximo año venga<br>con muchos proyectos<br><em>para construir.</em></div>')
        html = g.marco(cuerpo, pie="Servicio técnico oficial FEMA y GAMMA", rubro="FEMA · GAMMA",
                       tamano=tamano, clase=clase).replace('<div class="cuerpo', '<div class="cuerpo fiesta', 1)
        return html.replace("</div></body>", f'<div class="web">{WEB}</div></div></body>', 1) if WEB else html
    hist = pieza("1080x1920", "", [(700, 60, 90, "#FF6B00"), (820, 200, 50, "#111"), (620, 260, 40, "#FF6B00"),
                                   (760, 720, 70, "#FF6B00"), (880, 860, 36, "#111")])
    feed = pieza("1080x1350", "anuncio", [(720, 30, 70, "#FF6B00"), (840, 140, 40, "#111"), (640, 170, 30, "#FF6B00"),
                                          (800, 470, 56, "#FF6B00"), (900, 580, 30, "#111")])
    return [hist] if CARPETA.endswith("historia-feliz-2027") else [hist, feed]
