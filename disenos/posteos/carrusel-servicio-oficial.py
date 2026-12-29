"""Carrusel feed (4:5) — Servicio técnico oficial FEMA y GAMMA (6 placas: portada, 3 rubros, qué incluye y cierre).
Textos del usuario; fotos reales de productos FEMA (Drive / web).
"""
ID = "carrusel-servicio-oficial"
CARPETA = ""  # se completa al aprobar (sin "historia" = muro)

DIRECCION = "(dirección del taller) - (ciudad)"  # completar

PORTADA = ["69510211#FEMA", "69370211#FEMA", "69510058#FEMA", "69380358#FEMA", "69382024#FEMA", "69360058#FEMA"]
CONSTRUCCION = ["69510211#FEMA", "69380358#FEMA", "69510058#FEMA", "69510412#FEMA"]
JARDINERIA = ["69382024#FEMA", "69372075#FEMA", "69382600#FEMA", "69366641#FEMA"]
INDUSTRIA = ["69370640#FEMA", "69380340#FEMA", "69360578#FEMA", "800240#FEMA"]

ESTILO = """<style>
.anuncio .marca-h { top: 56px; }
.anuncio .marca-h .nombre { font-size: 36px; }
.anuncio .marca-h .rubro { font-size: 22px; }
.anuncio .pie-h { bottom: 44px; min-height: 84px; font-size: 32px; }
.cuerpo.serv { top: 130px; bottom: 150px; }
.cuerpo.serv.sin-pie { bottom: 50px; }
.ic svg { width: 78px; height: 78px; }
.t { font-family: "Titular"; font-weight: 900; font-size: 92px; line-height: .93; letter-spacing: -3px; margin-top: 16px; }
.t em { font-style: normal; color: var(--naranja); }
.x { font-weight: 600; font-size: 34px; line-height: 1.25; color: var(--gris-texto); margin-top: 16px; }
.x b { color: var(--negro); }
.grid { flex: 1; min-height: 0; display: grid; grid-template-columns: 1fr 1fr; grid-auto-rows: 1fr; gap: 18px 30px; margin-top: 30px; }
.grid.g3 { grid-template-columns: repeat(3, 1fr); }
.grid div { min-height: 0; display: flex; align-items: center; justify-content: center; }
.grid img { max-width: 100%; max-height: 100%; object-fit: contain; }
.frase { font-family: "Titular"; font-weight: 900; font-size: 50px; line-height: 1.05; margin-top: 18px; }
.frase em { font-style: normal; color: var(--naranja); }
.lista { list-style: none; margin-top: 40px; }
.lista li { display: flex; gap: 26px; align-items: center; font-family: "Titular"; font-weight: 700; font-size: 50px; line-height: 1.12; margin-bottom: 36px; }
.lista li svg { flex: none; width: 70px; height: 70px; }
.dir { font-family: "Titular"; font-weight: 900; font-size: 46px; line-height: 1.15; margin-top: 26px; }
.contacto { margin-top: auto !important; }
</style>"""

CHECK = '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="#FF6B00"/><path d="M28 52l15 15 30-32" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def placas(g):
    def grid(skus, clase=""):
        return f'<div class="grid {clase}">' + "".join(
            f'<div><img src="{g.foto(s)}"></div>' if g.foto(s) else "<div></div>" for s in skus) + "</div>"

    def m(cuerpo, pie=""):
        return g.marco(ESTILO + cuerpo, pie=pie, rubro="FEMA · GAMMA", tamano="1080x1350",
                       clase="anuncio").replace('<div class="cuerpo', '<div class="cuerpo serv', 1)

    ic = f'<div class="ic">{g.svg("llave")}</div>'
    portada = m(ic + '<div class="t">Servicio técnico<br><em>oficial FEMA<br>y GAMMA</em></div>'
                + '<div class="x">Reparación, repuestos y puesta<br>a punto de tus máquinas.</div>'
                + grid(PORTADA, "g3"))
    construccion = m('<div class="t">Para la<br><em>construcción</em></div>'
                     + '<div class="x">Reparamos y ponemos a punto pisones canguro,<br>generadores, hormigoneras, vibradores<br>de hormigón y fratachadoras.</div>' + grid(CONSTRUCCION)
                     + '<div class="frase">Que tu obra<br><em>no se detenga.</em></div>')
    jardineria = m('<div class="t">Para jardinería<br><em>y espacios verdes</em></div>'
                   + '<div class="x">Servicio para cortacéspedes, desmalezadoras,<br>bordeadoras, motosierras y cortacercos.</div>'
                   + grid(JARDINERIA) + '<div class="frase">Equipos listos<br><em>para la temporada.</em></div>')
    industria = m('<div class="t">Para la<br><em>industria</em></div>'
                  + '<div class="x">Atendemos compresores, generadores, electrobombas y herramientas neumáticas.</div>'
                  + grid(INDUSTRIA) + '<div class="frase">Menos paradas,<br><em>más producción.</em></div>')
    incluye = m('<div class="t">Todo en<br><em>un solo lugar</em></div><ul class="lista">'
                + "".join(f"<li>{CHECK}<span>{t}</span></li>" for t in [
                    "Servicio técnico oficial<br>FEMA y GAMMA", "Repuestos<br>para tu máquina",
                    "Puesta a punto de<br>herramientas y equipos", "Asesoramiento online"])
                + '</ul>', pie="Tu equipo en buenas manos.")
    cierre = m(ic + '<div class="t">Traé tu máquina<br>a <em>nuestro taller</em></div>'
               + f'<div class="dir">Visitanos en<br>{DIRECCION}</div>'
               + f'<div class="contacto"><div class="titulo-c">{g.svg("whatsapp")}Consultanos por WhatsApp</div>'
               + '<div class="numeros"><b>3515478486</b><b>3541618395</b></div></div>',
               pie="Servicio técnico oficial FEMA y GAMMA.")
    return [portada, construccion, jardineria, industria, incluye, cierre]
