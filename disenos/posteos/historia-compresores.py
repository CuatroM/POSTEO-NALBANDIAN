"""Historias — Domingo para equiparte: compresores FEMA (apertura, una placa por producto y cierre).
Productos: SINCRO PRODUCTOS FEMA BASE (datos/productos_fema.csv, export 22/11), solo con stock y con foto.
Precio = costo BaseLinker + 35 % + envío (10 % del costo, mín. $20.000): todas con envío gratis.
"""
ID = "historias-compresores"
CARPETA = "2026-11-22-historias-compresores-fema"

RUBRO = "Compresores FEMA"
ENVIO = "ENVÍO GRATIS POR TRANSPORTE CREDIFIN"
FOTO_APERTURA = "69370213#FEMA"

# (sku, título de la placa, bajada, nombre comercial, detalle)
PLACAS = [
    ("69370208-V-SIL-ST#FEMA", "Compresor<br><em>silencioso 50&nbsp;L</em>", "Aire a presión sin ruido.",
     "Compresor FEMA silencioso 1,3&nbsp;HP 50&nbsp;L", "Vertical, cárter seco, 150&nbsp;l/min, 220&nbsp;V"),
    ("69370211#FEMA", "Compresor<br><em>120 litros</em>", "Para el taller de todos los días.",
     "Compresor FEMA 2,5&nbsp;HP 120&nbsp;L", "220&nbsp;V, con ruedas, dos manómetros"),
    ("69370213#FEMA", "Compresor<br><em>a correa 120&nbsp;L</em>", "Más horas de trabajo continuo.",
     "Compresor FEMA a correa 3&nbsp;HP 120&nbsp;L", "220&nbsp;V, dos manómetros"),
    ("69370216#FEMA", "Compresor<br><em>a correa 180&nbsp;L</em>", "Potencia para el taller exigente.",
     "Compresor FEMA a correa 3&nbsp;HP 180&nbsp;L", "Monofásico, dos manómetros"),
    ("69370221#FEMA", "Compresor<br><em>a correa 280&nbsp;L</em>", "Gran reserva de aire, sin cortes.",
     "Compresor FEMA a correa 3&nbsp;HP 280&nbsp;L", "Monofásico, con patas y manómetro"),
    ("69370225#FEMA", "Compresor<br><em>a correa 330&nbsp;L</em>", "Para uso industrial.",
     "Compresor FEMA a correa 5,5&nbsp;HP 330&nbsp;L", "380&nbsp;V, dos manómetros"),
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
        '<div class="etiqueta">PRECIO ESPECIAL</div>'
        '<h1 style="font-size:124px">Domingo<br>para <em>equiparte</em></h1>'
        '<div class="bajada"><b>Compresores con precio especial.</b><br>Tu taller, siempre con aire a presión.</div>'
        + (f'<div class="foto-hero"><img src="{img}"></div>' if img else ""),
        pie="Envíos a todo el país.", rubro=RUBRO)

    productos = [g.marco(f'<div class="categoria">{titulo}</div><div class="sub-cat">{sub}</div>'
                         + g.productos([producto(g, sku, nombre, detalle)]), rubro=RUBRO)
                 for sku, titulo, sub, nombre, detalle in PLACAS]

    cierre = g.marco(
        '<h1 style="font-size:124px">Tu taller,<br>siempre con<br><em>aire a presión</em></h1>'
        '<div class="bajada">Compresores FEMA<br>con precio especial.</div>'
        f'<div class="contacto"><div class="titulo-c">{g.svg("whatsapp")}Consultanos por WhatsApp</div>'
        '<div class="numeros"><b>3515478486</b><b>3541618395</b></div></div>',
        pie="Envíos a todo el país.", rubro=RUBRO)

    return [apertura, *productos, cierre]
