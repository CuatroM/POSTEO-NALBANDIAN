"""Historias — Hidrolavadoras FEMA con stock (apertura, una placa por modelo y cierre).
Productos: SINCRO PRODUCTOS FEMA BASE (export 19/12). Precio = costo + 35 % + envío (10 %, mín. $20.000), redondeado a $500.
"""
ID = "historias-hidrolavadoras"
CARPETA = "2026-12-23-historias-hidrolavadoras-sin-recuadro"

RUBRO = "Hidrolavadoras FEMA"
ENVIO = "ENVÍO GRATIS POR TRANSPORTE CREDIFIN"
FOTO_APERTURA = "69377126#FEMA"

# (sku, título de la placa, bajada, nombre comercial, detalle)
PLACAS = [
    ("69377112#FEMA", "Hidrolavadora<br><em>118 bar</em>", "Compacta y liviana para la casa.",
     "Hidrolavadora eléctrica FEMA 118&nbsp;bar", "1720&nbsp;psi · 1400&nbsp;W · 220&nbsp;V · manguera de 5&nbsp;m"),
    ("69377117#FEMA", "Hidrolavadora<br><em>110 bar</em>", "El auto y la vereda como nuevos.",
     "Hidrolavadora eléctrica FEMA 110&nbsp;bar", "6,5&nbsp;l/min · 1400&nbsp;W · 220&nbsp;V · manguera de 5&nbsp;m"),
    ("69377126#FEMA", "Hidrolavadora<br><em>160 bar</em>", "Más potencia para patios y trabajos frecuentes.",
     "Hidrolavadora eléctrica FEMA 160&nbsp;bar", "7,4&nbsp;l/min · 2000&nbsp;W · 220&nbsp;V · manguera de 5&nbsp;m"),
    ("69377100#FEMA", "Hidrolavadora<br><em>a nafta 200&nbsp;bar</em>", "Uso profesional, sin necesidad de enchufe.",
     "Hidrolavadora a nafta FEMA 200&nbsp;bar", "Motor 7&nbsp;HP · 9,6&nbsp;l/min · manguera de 7,6&nbsp;m · lanza larga"),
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
        '<div class="etiqueta">ENVÍO GRATIS A TODO EL PAÍS</div>'
        '<h1 style="font-size:116px">Limpieza<br>a presión,<br><em>sin esfuerzo</em></h1>'
        '<div class="bajada">Auto, vereda, patio, pileta<br>y maquinaria. <b>Menos agua, más limpieza.</b></div>'
        + (f'<div class="foto-hero"><img src="{img}"></div>' if img else ""),
        pie="Eléctricas y a nafta, de 110 a 200 bar.", rubro=RUBRO)
    productos = [g.marco(f'<div class="categoria">{titulo}</div><div class="sub-cat">{sub}</div>'
                         + g.productos([producto(g, sku, nombre, detalle)]), rubro=RUBRO)
                 for sku, titulo, sub, nombre, detalle in PLACAS]

    cierre = g.marco(
        '<h1 style="font-size:116px">Dejá todo<br><em>como nuevo</em></h1>'
        '<div class="bajada"><b>Efectivo o transferencia,</b><br>o hasta 3 cuotas con Mercado Pago.<br>'
        'Llega en 3 a 6 días según la zona.</div>'
        f'<div class="contacto"><div class="titulo-c">{g.svg("whatsapp")}Consultanos por WhatsApp</div>'
        '<div class="numeros"><b>3515478486</b><b>3541618395</b></div></div>',
        pie="6 meses de garantía, servicio técnico<br>y envíos a todo el país.", rubro=RUBRO)
    return [apertura, *productos, cierre]
