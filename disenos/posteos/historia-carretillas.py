"""Historias — Carretillas y carros FEMA con stock (apertura, una placa por producto y cierre).
Productos: SINCRO PRODUCTOS FEMA BASE (export 19/12) + ficha técnica del catálogo FEMA.
Precio = costo + 35 % + envío (10 %, mín. $20.000), redondeado a $500.
"""
ID = "historias-carretillas"
CARPETA = "2026-12-23-historias-carretillas"

RUBRO = "Carretillas FEMA"
ENVIO = "ENVÍO GRATIS POR TRANSPORTE CREDIFIN"
FOTO_APERTURA = "69502150#FEMA"

# (sku, título de la placa, bajada, nombre comercial, detalle)
PLACAS = [
    ("69502135#FEMA", "Carretilla<br><em>2 posiciones</em>", "Se convierte en carro de 4 ruedas.",
     "Carretilla FEMA 2 posiciones 400&nbsp;kg", "Acero ultra reforzado · 2 ruedas neumáticas de 10&quot; y 2 giratorias"),
    ("69502111#FEMA", "Carretilla<br><em>plegable</em>", "Liviana y fácil de guardar.",
     "Carretilla plegable FEMA 60&nbsp;kg", "Aluminio · con sujeta cajón · 40&nbsp;x&nbsp;40&nbsp;x&nbsp;90&nbsp;cm"),
    ("69502150#FEMA", "Carretilla<br><em>doble uso</em>", "Dos ruedas o cuatro, según la carga.",
     "Carretilla plegable FEMA 200&nbsp;kg doble uso", "Aluminio · 4 ruedas neumáticas · 47&nbsp;x&nbsp;51&nbsp;x&nbsp;159&nbsp;cm"),
    ("69502138#FEMA", "Carretilla<br><em>para bidones</em>", "Llevá 4 bidones sin esfuerzo.",
     "Carretilla plegable FEMA 4 bidones", "Aluminio · hasta 200&nbsp;kg · ruedas neumáticas"),
    ("69502131#FEMA", "Carretilla<br><em>200&nbsp;kg</em>", "Resistente para el trabajo diario.",
     "Carretilla fija FEMA 200&nbsp;kg antichoque", "Aluminio · 2 manijas · ruedas neumáticas · 47&nbsp;x&nbsp;51&nbsp;x&nbsp;159&nbsp;cm"),
    ("69502186#FEMA", "Carro<br><em>3 bandejas</em>", "Orden y movilidad en el taller.",
     "Carro Duca 3 bandejas", "Acero · 4 ruedas de 75&nbsp;mm con freno · 70,6&nbsp;x&nbsp;35&nbsp;x&nbsp;66,5&nbsp;cm"),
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
        '<div class="etiqueta">CARRETILLAS Y CARROS</div>'
        '<h1 style="font-size:112px">Mové más,<br>con <em>menos<br>esfuerzo</em></h1>'
        '<div class="bajada">Plegables y fijas, de acero<br>y aluminio, para la obra,<br><b>el depósito o tu negocio.</b></div>'
        + (f'<div class="foto-hero"><img src="{img}"></div>' if img else ""),
        pie="Hasta 400&nbsp;kg de carga.", rubro=RUBRO)
    productos = [g.marco(f'<div class="categoria">{titulo}</div><div class="sub-cat">{sub}</div>'
                         + g.productos([producto(g, sku, nombre, detalle)]), rubro=RUBRO)
                 for sku, titulo, sub, nombre, detalle in PLACAS]

    cierre = g.marco(
        '<h1 style="font-size:116px">Cargá más,<br>cansate<br><em>menos</em></h1>'
        '<div class="bajada">Carretillas y carros FEMA<br>listos para llevar. <b>Hasta agotar stock.</b></div>'
        f'<div class="contacto"><div class="titulo-c">{g.svg("whatsapp")}Consultanos por WhatsApp</div>'
        '<div class="numeros"><b>3515478486</b><b>3541618395</b></div></div>',
        pie="6 meses de garantía, servicio técnico<br>y envíos a todo el país.", rubro=RUBRO)
    return [apertura, *productos, cierre]
