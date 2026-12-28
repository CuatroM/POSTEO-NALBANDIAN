"""Carrusel para el muro (4:5, 1080x1350) — Hidrolavadoras FEMA: portada, una por modelo y cierre.
Precio = costo BaseLinker + 50 % + envío (10 %, mín. $20.000), redondeado a $500. Base: export 26/12.
"""
ID = "carrusel-hidrolavadoras"
CARPETA = ""  # se completa al aprobar (carpeta sin "historia" = posteo de muro)

PRODUCTOS = [  # (sku, título, bajada, ficha)
    ("69377112#FEMA", "Hidrolavadora<br><em>118 bar</em>", "Compacta y liviana para la casa.",
     ["118 bar (1720 psi)", "Motor eléctrico 1400&nbsp;W · 220&nbsp;V", "Manguera de salida de 5&nbsp;m"]),
    ("69377117#FEMA", "Hidrolavadora<br><em>110 bar</em>", "El auto y la vereda como nuevos.",
     ["110 bar (1600 psi) · 6,5&nbsp;l/min", "Motor eléctrico 1400&nbsp;W · 220&nbsp;V", "Manguera de salida de 5&nbsp;m"]),
    ("69377126#FEMA", "Hidrolavadora<br><em>160 bar</em>", "Más potencia para trabajos frecuentes.",
     ["160 bar (2320 psi) · 7,4&nbsp;l/min", "Motor eléctrico 2000&nbsp;W · 220&nbsp;V", "Manguera de salida de 5&nbsp;m"]),
    ("69377100#FEMA", "Hidrolavadora<br><em>a nafta 200&nbsp;bar</em>", "Uso profesional, sin enchufe.",
     ["200 bar (2900 psi) · 9,6&nbsp;l/min", "Motor a nafta 7&nbsp;HP, 4 tiempos", "Manguera de 7,6&nbsp;m · lanza larga"]),
]

ESTILO = """<style>
.anuncio .marca-h { top: 56px; }
.anuncio .marca-h .nombre { font-size: 36px; }
.anuncio .marca-h .rubro { font-size: 22px; }
.anuncio .cuerpo { top: 130px; bottom: 150px; }
.anuncio .pie-h { bottom: 44px; min-height: 84px; font-size: 32px; }
.t { font-family: "Titular"; font-weight: 900; font-size: 96px; line-height: .92; letter-spacing: -3px; }
.t em { font-style: normal; color: var(--naranja); }
.b { font-weight: 600; font-size: 34px; color: var(--gris-texto); margin-top: 14px; line-height: 1.25; }
.b b { color: var(--negro); }
.f { flex: 1; min-height: 0; display: flex; align-items: center; justify-content: center; margin: 16px 0 10px; }
.f img { max-width: 100%; max-height: 100%; object-fit: contain; }
.ficha { list-style: none; font-weight: 600; font-size: 28px; line-height: 1.35; }
.ficha li::before { content: ""; display: inline-block; width: 12px; height: 12px; background: var(--naranja); margin-right: 12px; }
.pr-row { display: flex; align-items: flex-end; justify-content: space-between; gap: 18px; margin-top: 14px; }
.pr { font-family: "Titular"; font-weight: 900; font-size: 118px; line-height: .85; letter-spacing: -5px; color: var(--naranja); }
.env { flex: none; background: var(--negro); color: #fff; font-family: "Titular"; font-weight: 900; font-size: 26px; line-height: 1.1;
  letter-spacing: 2px; padding: 14px 20px; text-align: center; }
.env b { display: block; color: var(--naranja); font-size: 34px; letter-spacing: 1px; }
.lista { list-style: none; margin-top: 40px; font-family: "Titular"; font-weight: 700; font-size: 44px; line-height: 1.2; }
.lista li { display: flex; gap: 22px; align-items: flex-start; margin-bottom: 30px; }
.lista li i { flex: none; width: 22px; height: 22px; background: var(--naranja); margin-top: 14px; }
.lista li span small { display: block; font-family: "Texto"; font-weight: 600; font-size: 30px; color: var(--gris-texto); margin-top: 4px; }
.cont { margin-top: auto; border: 4px solid var(--negro); padding: 26px 30px; }
.cont .c1 { display: flex; align-items: center; gap: 14px; font-family: "Titular"; font-weight: 900; font-size: 36px; }
.cont .c1 svg { width: 50px; height: 50px; }
.cont .c2 { font-family: "Titular"; font-weight: 900; font-size: 64px; color: var(--naranja); letter-spacing: -2px; margin-top: 8px; line-height: 1.05; }
</style>"""


def placas(g):
    base = g.base()
    m = dict(rubro="Hidrolavadoras FEMA", tamano="1080x1350", clase="anuncio")
    hero = g.foto("69377126#FEMA")
    portada = g.marco(ESTILO
        + '<div class="t" style="font-size:104px">Dejá todo<br><em>como nuevo</em></div>'
        + '<div class="b">Hidrolavadoras FEMA eléctricas y a nafta,<br><b>de 110 a 200 bar.</b> Deslizá y elegí la tuya 👉</div>'
        + (f'<div class="f"><img src="{hero}"></div>' if hero else ""),
        pie="Envío gratis a todo el país por Correo Credifin.", **m)
    slides = [portada]
    for sku, tit, baj, ficha in PRODUCTOS:
        b = base[sku]
        if float(b["stock"] or 0) <= 0:
            print(f"  ATENCIÓN {sku}: sin stock")
        img = g.foto(sku)
        slides.append(g.marco(ESTILO
            + f'<div class="t">{tit}</div><div class="b">{baj}</div>'
            + (f'<div class="f"><img src="{img}"></div>' if img else '<div class="f"></div>')
            + '<ul class="ficha">' + "".join(f"<li>{x}</li>" for x in ficha) + "</ul>"
            + f'<div class="pr-row"><div class="pr">{g.pesos(g.precio_envio_gratis(b["costo"]))}</div>'
            + '<div class="env">ENVÍO GRATIS<b>CREDIFIN</b></div></div>', **m))
    cierre = g.marco(ESTILO
        + '<div class="t">¿Cómo<br><em>comprás?</em></div>'
        + '<ul class="lista">'
        + '<li><i></i><span>Envío gratis por Correo Credifin<small>Llega en 3 a 6 días según la zona</small></span></li>'
        + '<li><i></i><span>Vía Cargo: + $25.000<small>Entrega en sucursal</small></span></li>'
        + '<li><i></i><span>Efectivo o transferencia<small>o hasta 6 cuotas con Mercado Pago</small></span></li>'
        + '</ul>'
        + f'<div class="cont"><div class="c1">{g.svg("whatsapp")}Consultanos por WhatsApp</div>'
        + '<div class="c2">3515478486<br>3541618395</div></div>',
        pie="6 meses de garantía y servicio técnico.", **m)
    slides.append(cierre)
    return slides
