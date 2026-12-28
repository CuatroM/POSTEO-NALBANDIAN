"""Historias — Tanques de combustible FEMA con kit surtidor (apertura, una placa por tanque y cierre).
Productos: SINCRO PRODUCTOS FEMA BASE (export 26/12). Precio = costo + 50 % + envío (10 %, mín. $20.000), redondeado a $500.
"""
ID = "historias-tanques-combustible"
CARPETA = "2026-12-28-historias-tanques-combustible-precio-nuevo"

RUBRO = "Combustible FEMA"
ENVIO = "ENVÍO GRATIS POR TRANSPORTE CREDIFIN"
FOTO_APERTURA = "69320100#FEMA"

# (sku, título de la placa, bajada, nombre comercial, detalle)
PLACAS = [
    ("69320100#FEMA", "Tanque<br><em>100 litros</em>", "Combustible a mano en el campo o la obra.",
     "Tanque de combustible FEMA 100&nbsp;L con kit surtidor", "Bomba 40&nbsp;l/min · manguera de 4&nbsp;m · pistola · cable a batería"),
    ("69320600-EF#FEMA", "Tanque<br><em>600 litros</em>", "Con filtro, para cargar limpio y seguro.",
     "Tanque de combustible FEMA 600&nbsp;L con kit surtidor y filtro", "Bomba 40&nbsp;l/min · manguera de 4&nbsp;m · pistola · cable a batería"),
    ("69320950#FEMA", "Tanque<br><em>950 litros</em>", "Gran reserva para flotas y maquinaria.",
     "Tanque de combustible FEMA 950&nbsp;L con kit surtidor", "Bomba 40&nbsp;l/min · manguera de 4&nbsp;m · pistola · cable a batería"),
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
    img = g.foto(FOTO_APERTURA)
    apertura = g.marco(
        '<div class="etiqueta">ENVÍO GRATIS A TODO EL PAÍS</div>'
        '<h1 style="font-size:112px">Tu propio<br><em>surtidor</em>,<br>donde trabajes</h1>'
        '<div class="bajada">Tanques de 100, 600 y 950 litros<br><b>con kit surtidor completo.</b></div>'
        + (f'<div class="foto-hero"><img src="{img}"></div>' if img else ""),
        pie="Para el campo, la obra, flotas y maquinaria.", rubro=RUBRO)
    productos = [g.marco(f'<div class="categoria">{titulo}</div><div class="sub-cat">{sub}</div>'
                         + g.productos([producto(g, sku, nombre, detalle)]), rubro=RUBRO)
                 for sku, titulo, sub, nombre, detalle in PLACAS]

    cierre = g.marco(
        '<h1 style="font-size:116px">Cargá<br>combustible<br><em>sin viajar</em></h1>'
        '<div class="bajada"><b>Efectivo o transferencia,</b><br>o hasta 3 cuotas con Mercado Pago.<br>'
        'Llega en 3 a 6 días según la zona.</div>'
        f'<div class="contacto"><div class="titulo-c">{g.svg("whatsapp")}Consultanos por WhatsApp</div>'
        '<div class="numeros"><b>3515478486</b><b>3541618395</b></div></div>',
        pie="6 meses de garantía, servicio técnico<br>y envíos a todo el país.", rubro=RUBRO)
    return [apertura, *productos, cierre]
