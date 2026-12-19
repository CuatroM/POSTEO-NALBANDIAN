"""Historias — Compresores a tornillo Duca (apertura, una placa por modelo y cierre).
Productos: SINCRO PRODUCTOS FEMA BASE (export 19/12) + ficha técnica del catálogo FEMA.
Precio = costo + 35 % + envío (10 %, mín. $20.000), redondeado a $500.
"""
ID = "historias-compresores-tornillo"
CARPETA = "2026-12-21-historias-compresores-tornillo"

RUBRO = "Compresores Duca"
ENVIO = "ENVÍO GRATIS POR TRANSPORTE CREDIFIN"
FOTO_APERTURA = "69370640#FEMA"

# (sku, título de la placa, bajada, nombre comercial, detalle)
PLACAS = [
    ("69370640#FEMA", "Tornillo<br><em>7,5&nbsp;HP</em>", "Ultracompacto para talleres y gomerías.",
     "Compresor a tornillo Duca 7,5&nbsp;HP", "5,5&nbsp;kW · hasta 0,5&nbsp;m³/min · 180&nbsp;kg · 380&nbsp;V"),
    ("69370645#FEMA", "Tornillo<br><em>15&nbsp;HP</em>", "Para carpinterías, metalúrgicas y pintura.",
     "Compresor a tornillo Duca 15&nbsp;HP", "11&nbsp;kW · hasta 1,7&nbsp;m³/min · 300&nbsp;kg · 380&nbsp;V"),
    ("69370652#FEMA", "Tornillo<br><em>30&nbsp;HP</em>", "Alta capacidad para plantas industriales.",
     "Compresor a tornillo Duca 30&nbsp;HP", "22&nbsp;kW · hasta 3,5&nbsp;m³/min · 420&nbsp;kg · 380&nbsp;V"),
]

COSTOS_MANUALES = {}


def producto(g, sku, nombre, detalle):
    b = g.base().get(sku)
    costo = COSTOS_MANUALES.get(sku) or (b and b["costo"])
    if b and float(b["stock"] or 0) <= 0:
        print(f"  ATENCIÓN {sku}: sin stock en la base")
    if not g.foto(sku):
        print(f"  ATENCIÓN {sku}: sin foto")
    d = {"sku": sku, "nombre": nombre, "detalle": detalle, "envio": ENVIO, "mostrar_sku": True}
    if costo:
        d["costo"] = costo
    else:
        d["precio_pendiente"] = True
    return d


def placas(g):
    img = g.foto(FOTO_APERTURA)
    img = g.foto(FOTO_APERTURA)
    apertura = g.marco(
        '<div class="etiqueta">NUEVOS COMPRESORES A TORNILLO</div>'
        '<h1 style="font-size:112px">Aire continuo,<br><em>menos<br>consumo</em></h1>'
        '<div class="bajada">Velocidad variable VSD, panel digital<br>táctil y <b>cabina insonorizada.</b></div>'
        + (f'<div class="foto-hero"><img src="{img}"></div>' if img else ""),
        pie="Trabajan a 8, 10 o 13 bar,<br>según tu proceso.", rubro=RUBRO)
    productos = [g.marco(f'<div class="categoria">{titulo}</div><div class="sub-cat">{sub}</div>'
                         + g.productos([producto(g, sku, nombre, detalle)]), rubro=RUBRO)
                 for sku, titulo, sub, nombre, detalle in PLACAS]

    cierre = g.marco(
        '<h1 style="font-size:116px">Tu industria,<br>con aire<br><em>sin cortes</em></h1>'
        '<div class="bajada">Compresores a tornillo Duca<br>de 7,5 a 30&nbsp;HP.<br><b>Consultanos por tu modelo.</b></div>'
        f'<div class="contacto"><div class="titulo-c">{g.svg("whatsapp")}Consultanos por WhatsApp</div>'
        '<div class="numeros"><b>3515478486</b><b>3541618395</b></div></div>',
        pie="6 meses de garantía, servicio técnico<br>y envíos a todo el país.", rubro=RUBRO)
    return [apertura, *productos, cierre]
