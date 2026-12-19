"""Historias — Verano: gazebos FEMA 3x3 (apertura, una placa por modelo y cierre).
Productos: SINCRO PRODUCTOS FEMA BASE (export 19/12) + ficha técnica del catálogo FEMA (Gazebos.pdf).
Precio = costo + 35 % + envío (10 %, mín. $20.000), redondeado a $500.
"""
ID = "historias-gazebos-verano"
CARPETA = "2026-12-19-historias-gazebos-verano"

RUBRO = "Verano FEMA"
ENVIO = "ENVÍO GRATIS POR TRANSPORTE CREDIFIN"
AMBIENTE = "gazebos-ambiente"  # foto del catálogo FEMA (Gazebos.pdf)

# (sku, título, bajada, nombre comercial, detalle de ficha técnica). Cada modelo viene en azul o verde.
PLACAS = [
    ("9950048#FEMA", "Gazebo 3x3<br><em>de acero</em>", "Tu sombra lista en minutos.",
     "Gazebo FEMA 3x3 de acero", "Lona 420D PVC impermeable · altura regulable en 4 puntos · azul o verde"),
    ("9950054#FEMA", "Gazebo 3x3<br><em>con laterales</em>", "Sombra y reparo del viento en tres lados.",
     "Gazebo FEMA 3x3 acero +&nbsp;3&nbsp;laterales", "Lona 420D PVC impermeable · lateral de 9&nbsp;m · azul o verde"),
    ("9950056#FEMA", "Gazebo 3x3<br><em>de aluminio</em>", "Más liviano, más resistente, más premium.",
     "Gazebo FEMA 3x3 aluminio +&nbsp;3&nbsp;laterales", "Tubos hexagonales de 40&nbsp;mm · lona 800D PVC · laterales con ventanas · azul o verde"),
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
    amb = g.foto(AMBIENTE)
    apertura = g.marco(
        f'<div class="etiqueta">NUEVOS GAZEBOS FEMA</div>'
        '<h1 style="font-size:116px">Tu sombra<br>para todo<br>el <em>verano</em></h1>'
        '<div class="bajada">Gazebos 3x3 de acero y aluminio,<br><b>con o sin laterales.</b></div>'
        + (f'<div class="foto-hero"><img src="{amb}"></div>' if amb else ""),
        pie="Patio, pileta, camping o feria:<br>sombra donde la necesites.", rubro=RUBRO)

    productos = [g.marco(f'<div class="categoria">{titulo}</div><div class="sub-cat">{sub}</div>'
                         + g.productos([producto(g, sku, nombre, detalle)]), rubro=RUBRO)
                 for sku, titulo, sub, nombre, detalle in PLACAS]

    cierre = g.marco(
        f'<div style="width:120px;height:120px">{g.svg("sol")}</div>'
        '<h1 style="font-size:120px">Armá tu<br><em>sombra</em><br>y disfrutá</h1>'
        '<div class="bajada">Gazebos FEMA listos para llevar,<br>en azul o verde. <b>Hasta agotar stock.</b></div>'
        f'<div class="contacto"><div class="titulo-c">{g.svg("whatsapp")}Consultanos por WhatsApp</div>'
        '<div class="numeros"><b>3515478486</b><b>3541618395</b></div></div>',
        pie="6 meses de garantía, servicio técnico<br>y envíos a todo el país.", rubro=RUBRO)

    return [apertura, *productos, cierre]
