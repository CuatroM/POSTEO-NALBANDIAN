"""Historias — Navidad: pisones FEMA con stock (apertura, una placa por pisón y cierre).
Productos: SINCRO PRODUCTOS FEMA BASE (export 13/12). Precio = costo + 35 % + envío (10 %, mín. $20.000), redondeado a $500.
"""
ID = "historias-pisones-navidad"
CARPETA = "2026-12-14-historias-pisones-navidad"

RUBRO = "Pisones FEMA"
ENVIO = "ENVÍO GRATIS POR TRANSPORTE CREDIFIN"
FOTO_APERTURA = "69510211#FEMA"

# (sku, título de la placa, bajada, nombre comercial, detalle)
PLACAS = [
    ("69510207#FEMA", "Pisón<br><em>EC80 4&nbsp;HP</em>", "Compactación firme para cada obra.",
     "Pisonador FEMA EC80 4&nbsp;HP", "Motor OHV tipo Robin 149&nbsp;cc, doble filtro de aire, servicio pesado"),
    ("69510211#FEMA", "Pisón<br><em>GR7H 5,5&nbsp;HP</em>", "Más potencia para suelos exigentes.",
     "Pisonador FEMA GR7H16M 5,5&nbsp;HP", "Motor GX160, filtro de aire profesional, placa 300&nbsp;x&nbsp;280&nbsp;mm"),
    ("69510215#FEMA", "Pisón<br><em>F-66 Honda</em>", "Motor Honda, rendimiento profesional.",
     "Pisonador FEMA F-66 3&nbsp;HP", "Motor Honda GX100, doble filtro de aire, placa 300&nbsp;x&nbsp;280&nbsp;mm"),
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
    apertura = g.marco(
        '<div class="etiqueta">NAVIDAD CON OFERTAS</div>'
        '<h1 style="font-size:112px">El regalo<br>que todo<br><em>constructor</em><br>quiere</h1>'
        '<div class="bajada"><b>Un equipo que rinde.</b></div>'
        + (f'<div class="foto-hero"><img src="{img}"></div>' if img else ""),
        pie="Navidad con ofertas en equipos<br>para la construcción.", rubro=RUBRO)

    productos = [g.marco(f'<div class="categoria">{titulo}</div><div class="sub-cat">{sub}</div>'
                         + g.productos([producto(g, sku, nombre, detalle)]), rubro=RUBRO)
                 for sku, titulo, sub, nombre, detalle in PLACAS]

    cierre = g.marco(
        '<h1 style="font-size:120px">Equipá<br>tu obra antes<br>de <em>fin de año</em></h1>'
        '<div class="bajada">Pisones FEMA con precio<br>de Navidad. <b>Hasta agotar stock.</b></div>'
        f'<div class="contacto"><div class="titulo-c">{g.svg("whatsapp")}Consultanos por WhatsApp</div>'
        '<div class="numeros"><b>3515478486</b><b>3541618395</b></div></div>',
        pie="6 meses de garantía, servicio técnico<br>y envíos a todo el país.", rubro=RUBRO)

    return [apertura, *productos, cierre]
