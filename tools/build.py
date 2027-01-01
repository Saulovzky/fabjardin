#!/usr/bin/env python3
"""
Genera todas las páginas de Fabjardin.

Uso:  python3 tools/build.py

Aquí viven el menú (NAV), los datos de contacto, los servicios y el texto de
cada página. Después de editar algo, vuelve a ejecutarlo y sube los .html
resultantes. Las fotos de servicios se detectan solas: si existe
images/servicios/<archivo>.webp, aparece en la página de Laboratorio.
"""
import json
import math
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_URL = "https://fabjardin.com"
NAME = "Fabjardin"
TAGLINE = "Centro de Innovación y Tecnologías Creativas"

CONTACT = {
    "email": "info@fabjardin.com",
    "tel_label": "55 7657 1685",
    "tel_href": "+525576571685",
    "wa": "https://wa.me/525576571685?text=Hola%20Fabjardin%2C%20quiero%20m%C3%A1s%20informaci%C3%B3n",
    "address": "C. 5 de Febrero No. 23, Col. La Bomba, C.P. 56600, Chalco de Díaz Covarrubias, Estado de México",
    "maps": "https://maps.app.goo.gl/UQqeSkzYNFNghbhFA",
}
IMPACT_REPORT = "https://heyzine.com/flip-book/5ed696c717.html#page/1"
IMPACT_EMBED = "https://heyzine.com/flip-book/5ed696c717.html"
MENCIONES_ID = "1-1WrQYKHlLJjEo2LxpB4wvuJF1AK_56E"
MENCIONES_VER = f"https://drive.google.com/file/d/{MENCIONES_ID}/view?usp=drive_link"
MENCIONES_EMBED = f"https://drive.google.com/file/d/{MENCIONES_ID}/preview"
FABLAB_NETWORK = "https://www.fablabs.io/"
FABLAB_PERFIL = "https://fablabs.io/labs/fabjardin"

# --------------------------------------------------------------------------
# Menú: (etiqueta, enlace, [(subetiqueta, enlace)])
# --------------------------------------------------------------------------
NAV = [
    ("Nosotros", "nosotros.html", [
        ("Quiénes somos", "nosotros.html"), ("Impacto", "nosotros.html#impacto"), ("Red FabLab y aliados", "nosotros.html#red")]),
    ("Laboratorio", "laboratorio.html", [
        ("Servicios y tecnologías", "laboratorio.html#servicios"), ("Para qué sirve cada equipo", "laboratorio.html#equipamiento")]),
    ("Innovación y emprendimiento", "innovacion-y-emprendimiento.html", [
        ("¿Para quién?", "innovacion-y-emprendimiento.html#para-quien"), ("Servicios", "innovacion-y-emprendimiento.html#servicios")]),
    ("Educación", "educacion.html", [
        ("Talleres y cursos", "educacion.html#talleres"), ("Instituciones", "educacion.html#instituciones")]),
    ("Comunidad", "comunidad.html", [
        ("Eventos y agenda", "comunidad.html#agenda"), ("Noticias", "comunidad.html#noticias")]),
]
NAV_CTA = ("Hablemos", "contacto.html")

# --------------------------------------------------------------------------
# Servicios de fabricación: (nombre, foto, qué hace, qué se puede hacer)
# --------------------------------------------------------------------------
SERVICES = [
    ("Corte láser CO2", "corte-laser-co2.webp", "Para cortar y grabar madera, acrílico, cartón, cuero, papel y textiles.",
     "Desde maquetas arquitectónicas y cajas personalizadas hasta grabado en cuero y joyería en acrílico."),
    ("Grabado láser UV", "grabado-laser-uv.webp", "Para grabar metales desnudos y materiales delicados.",
     "Personalizar joyería, marcar códigos, logos o QRs en herramientas y piezas industriales, grabar cristalería, cerámica y componentes electrónicos."),
    ("Prensas de calor", "prensas-de-calor.webp", "Sublimación o vinil textil sobre diversos materiales, con presión y temperatura exactas.",
     "Desde estampar playeras y bolsas, aplicar vinil textil en ropa deportiva, hasta personalizar artículos como tazas, termos y mousepads."),
    ("Impresión 3D de filamento", "impresion-3d-filamento.webp", "Para materializar volúmenes y geometrías complejas con plásticos de uso hobby y técnico.",
     "Prototipos rápidos, piezas de repuesto, figuras artísticas, maquetas y piezas funcionales."),
    ("Impresión 3D de resina", "impresion-3d-resina.webp", "Para materializar volúmenes y geometrías complejas con altísima resolución.",
     "Piezas con detalles finos, como miniaturas, joyería o modelismo."),
    ("Router CNC", "router-cnc.webp", "Para cortar tableros completos de madera, MDF, OSB, aluminio o plásticos de ingeniería.",
     "Mobiliario (sillas, mesas, estanterías), stands para ferias, estructuras paramétricas y moldes grandes."),
    ("Corte de vinil", "corte-de-vinil.webp", "Para cortar vinil adhesivo, vinil textil, cobre adhesivo o dibujar con bolígrafo en gran formato.",
     "Stickers, rotulación de ventanas, vinil textil para estampar camisetas (heat transfer) y circuitos flexibles de cobre."),
    ("Circuitos", "circuitos.webp", "Para complementar proyectos que integren iluminación, electricidad o electrónica.",
     "Desde iluminar un logo y construir letreros neón hasta darle movimiento con motores a una base de pastel o a una maqueta."),
    ("Escáner 3D", "escaner-3d.webp", "Para capturar y digitalizar objetos reales y convertirlos en un archivo digital editable.",
     "Desde crear el plano de una pieza rota o antigua para hacer un repuesto, hasta digitalizar artesanías o partes del cuerpo para personalización médica."),
    ("Asesoría y diseño", "asesoria-y-diseno.webp", "Más que máquinas: revisamos contigo tu proyecto y te sugerimos el mejor camino.",
     "Prototipado, servicio de modelado 3D y CAD, servicios de vectorización y consultoría para desarrollo de producto."),
    ("Mantenimiento de equipos", "mantenimiento-impresora-3d-chalco.webp", "Mantenimiento preventivo y correctivo de impresoras 3D y cortadoras láser.",
     "Limpieza, calibración, diagnóstico y reparación para que tu equipo vuelva a trabajar bien y dure más."),
]
SERVICE_OPTIONS = [s[0] for s in SERVICES] + [
    "Innovación y emprendimiento", "Educación / talleres", "Otro / no estoy seguro",
]

# Hoja de la portada: (máquina, trabaja con, sirve para)
HOJA = [
    ("Corte láser CO2", "Madera, acrílico, cartón, cuero, papel y textiles", "Maquetas, cajas personalizadas, grabado en cuero y joyería en acrílico"),
    ("Grabado láser UV", "Metales desnudos, cristalería, cerámica y componentes electrónicos", "Joyería personalizada, códigos QR y logos en herramientas y piezas industriales"),
    ("Prensas de calor", "Playeras, bolsas, tazas, termos y mousepads", "Sublimación y vinil textil con presión y temperatura exactas"),
    ("Impresión 3D de filamento", "Plásticos de uso hobby y técnico", "Prototipos, repuestos, figuras, maquetas y piezas funcionales"),
    ("Impresión 3D de resina", "Resina de alta resolución", "Miniaturas, joyería, modelismo y piezas con detalle fino"),
    ("Router CNC", "Madera, MDF, OSB, aluminio y plásticos de ingeniería", "Mobiliario, stands para ferias, estructuras paramétricas y moldes"),
    ("Corte de vinil", "Vinil adhesivo, vinil textil y cobre adhesivo", "Stickers, rotulación de ventanas, camisetas y circuitos flexibles"),
    ("Circuitos", "Iluminación, motores y electrónica", "Letreros neón, logos iluminados y maquetas con movimiento"),
    ("Escáner 3D", "Objetos reales de 1 cm a 2 m", "Escáner portátil Creality Pika, en el taller o en tu lugar: planos de piezas rotas, digitalizar artesanías y personalización médica"),
    ("Asesoría y diseño", "Tu idea o tus archivos", "Modelado 3D y CAD, vectorización y consultoría de producto"),
    ("Mantenimiento de equipos", "Impresoras 3D y cortadoras láser", "Mantenimiento preventivo y correctivo: limpieza, calibración y reparación"),
]

EJES = [
    ("Laboratorio", "laboratorio.html", "Fabricación digital y uso del taller, con la maquinaria lista para usar."),
    ("Innovación y emprendimiento", "innovacion-y-emprendimiento.html", "Orientación, asesoría, formación y comunidad para despegar tu idea o proyecto, sea del tamaño que sea."),
    ("Educación", "educacion.html", "Talleres, formaciones intensivas y programas para escuelas, empresas y nuestra comunidad."),
    ("Comunidad", "comunidad.html", "Eventos, proyectos y personas con las que creamos en conjunto."),
]

DIFERENCIALES = [
    ("Innovación InHouse", "Máquinas y procesos en un solo lugar, listo para usar."),
    ("Certificación global", "Operamos bajo los estándares de la FabLab Network."),
    ("Agilidad radical", "De la idea al producto, sin mínimos de producción."),
    ("Hiper-personalización", "Fabricación de piezas únicas que la industria masiva no puede atender."),
    ("Socios de la innovación", "Know-how técnico y acompañamiento en diseño y metodologías."),
]
FAB_MIT = "https://fab.cba.mit.edu/"
MANIFIESTO = [
    "Haz solo una pieza, o las que necesites.",
    "Todo lo que necesitas para fabricar, en un solo lugar.",
    ("Parte de una red mundial de laboratorios de fabricación.", FAB_MIT, "Conoce la red"),
    "Te acompañamos desde el 0, hasta el 1.",
]
# Equipamiento por área: (área, qué cubre, [nombres de máquinas de HOJA])
EQUIPO = [
    ("Corte y grabado láser", "Dos tecnologías láser: una para cortar y grabar materiales orgánicos, otra para marcar metales y materiales delicados.", ["Corte láser CO2", "Grabado láser UV"]),
    ("Impresión 3D", "Filamento para piezas funcionales y resina para alta resolución.", ["Impresión 3D de filamento", "Impresión 3D de resina"]),
    ("Router CNC", "Corte de tableros completos y de formatos grandes.", ["Router CNC"]),
    ("Textil y personalización", "Sublimación, vinil textil, stickers y rotulación.", ["Prensas de calor", "Corte de vinil"]),
    ("Electrónica", "Iluminación, circuitos y movimiento con motores para tus prototipos.", ["Circuitos"]),
    ("Escaneo y diseño 3D", "Pasar de lo real a lo digital y viceversa: escáner, modelado CAD y vectorización.", ["Escáner 3D", "Asesoría y diseño"]),
    ("Mantenimiento de equipos", "Mantenimiento preventivo y correctivo de impresoras 3D y cortadoras láser.", ["Mantenimiento de equipos"]),
]


# --------------------------------------------------------------------------
# Piezas de HTML
# --------------------------------------------------------------------------
TONOS = {  # color de acento por página (paleta en css/styles.css)
    "index": "lima", "nosotros": "azul", "laboratorio": "lima", "innovacion-y-emprendimiento": "cian",
    "educacion": "sol", "comunidad": "lila", "contacto": "lima",
}


def hay(ruta):
    return os.path.exists(os.path.join(ROOT, ruta))


def foto(ruta, alt="", clase=""):
    """<img> si el archivo existe; si no, cadena vacía (queda el color de la paleta)."""
    if not hay(ruta):
        return ""
    c = f' class="{clase}"' if clase else ""
    try:
        from PIL import Image as _Im
        with _Im.open(os.path.join(ROOT, ruta)) as _im:
            wh = f' width="{_im.width}" height="{_im.height}"'
    except Exception:
        wh = ""
    return f'<img{c} src="{ruta}"{wh} alt="{escape(alt)}" loading="lazy" decoding="async">'


def rebanadas():
    """Mini columnas con imágenes recortadas; al pasar el cursor una se abre completa (images/educacion/*.webp)."""
    d = os.path.join(ROOT, "images", "educacion")
    fotos = sorted(f for f in os.listdir(d) if f.endswith(".webp"))[:6] if os.path.isdir(d) else []
    colores = ["sol", "coral", "lima", "cian", "lila", "azul"]
    if fotos:
        def _wh(f):
            try:
                from PIL import Image as _Im
                with _Im.open(os.path.join(d, f)) as _im:
                    return f' width="{_im.width}" height="{_im.height}"'
            except Exception:
                return ""
        cols = "".join(f'<figure class="reb" tabindex="0"><img src="images/educacion/{f}"{_wh(f)} alt="Actividad en Fabjardin" loading="eager" decoding="async"></figure>' for f in fotos)
    else:
        cols = "".join(f'<figure class="reb t-{c}" tabindex="0"></figure>' for c in colores[:4])
    return f'<div class="rebanadas">{cols}</div>'


def mosaico(slug):
    """Tres formas de color a la derecha del encabezado; aceptan fotos images/hero/<pagina>-1..3.webp."""
    base = slug.replace(".html", "")
    if base == "educacion":
        return rebanadas()
    formas = "".join(f'<span class="m{i}">{foto(f"images/hero/{base}-{i}.webp")}</span>' for i in (1, 2, 3))
    return f'<div class="mosaico" aria-hidden="true">{formas}</div>'


FLECHA = ('<svg class="flecha" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" '
          'stroke-linecap="square" aria-hidden="true"><path d="M3 12h17M13 5l7 7-7 7"/></svg>')


def cot(servicio=""):
    return "contacto.html" + (f"?servicio={servicio.replace(' ', '%20')}" if servicio else "")


def cabecera(actual):
    items = []
    for label, href, kids in NAV:
        cur = ' aria-current="page"' if href.split("#")[0] == actual else ""
        subs = "".join(f'<a href="{h}">{escape(l)}</a>' for l, h in kids)
        items.append(f'<li class="tiene-sub"><a class="enlace" href="{href}"{cur}>{escape(label)}</a><div class="sub">{subs}</div></li>')
    cl, ch = NAV_CTA
    return f"""<header class="cabecera">
  <div class="contenedor">
    <a class="marca-logo" href="index.html" aria-label="{NAME}, inicio"><img src="images/logo-blanco.png" alt="{NAME} · {TAGLINE}" width="681" height="181"></a>
    <nav class="nav" id="menu-principal" aria-label="Principal">
      <ul>{''.join(items)}</ul>
      <a class="boton boton--lima" href="{ch}">{escape(cl)}</a>
    </nav>
    <button class="boton-menu" aria-expanded="false" aria-controls="menu-principal">Menú</button>
  </div>
</header>"""


MAPA = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3766.314326419251!2d-98.89386162547895!3d19.268692381975946!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85ce1fd58ad5ab77%3A0xfa9b490e87970e4a!2sFABJardin!5e0!3m2!1ses!2ses!4v1793065188727!5m2!1ses!2ses"

WA_ICONO = '<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path fill="currentColor" d="M16.04 3C9.4 3 4 8.4 4 15.03c0 2.12.55 4.19 1.6 6.01L4 29l8.12-1.57a12 12 0 0 0 3.92.66C22.68 28.1 28 22.7 28 16.07 28 9.4 22.7 3 16.04 3zm0 22.04c-1.2 0-2.38-.32-3.4-.93l-.24-.15-4.82.93.97-4.7-.16-.25a9.9 9.9 0 0 1-1.52-5.3c0-5.5 4.47-9.97 9.98-9.97 5.5 0 9.97 4.47 9.97 9.97 0 5.5-4.47 10.4-9.78 10.4zm5.47-7.46c-.3-.15-1.77-.87-2.04-.97-.28-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.27-.47-2.41-1.5-.9-.8-1.5-1.78-1.67-2.08-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.38-.02-.53-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.5h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.22 3.08c.15.2 2.1 3.2 5.08 4.49.7.3 1.26.48 1.69.62.7.22 1.35.19 1.86.12.57-.08 1.77-.72 2.02-1.42.25-.7.25-1.3.17-1.42-.07-.13-.27-.2-.57-.35z"/></svg>'


REDES = [
    ("Facebook", "https://www.facebook.com/FABBJardin",
     '<path fill="currentColor" d="M13.5 22v-8.2h2.8l.5-3.3h-3.3V8.4c0-.96.4-1.7 1.8-1.7h1.6V3.8c-.3 0-1.3-.1-2.4-.1-2.5 0-4.1 1.5-4.1 4.2v2.6H7.6v3.3h2.8V22z"/>'),
    ("Instagram", "https://www.instagram.com/fabbjardin/",
     '<path fill="none" stroke="currentColor" stroke-width="1.9" d="M7.5 3.5h9a4 4 0 0 1 4 4v9a4 4 0 0 1-4 4h-9a4 4 0 0 1-4-4v-9a4 4 0 0 1 4-4z"/><circle cx="12" cy="12" r="3.9" fill="none" stroke="currentColor" stroke-width="1.9"/><circle cx="17.3" cy="6.8" r="1.2" fill="currentColor"/>'),
    ("TikTok", "https://www.tiktok.com/@fabjardin",
     '<path fill="currentColor" d="M16.6 3h-2.9v12.2a2.6 2.6 0 1 1-2.6-2.6c.3 0 .5 0 .8.1V9.6a5.5 5.5 0 1 0 4.7 5.4V8.9a6.6 6.6 0 0 0 3.8 1.2V7.2a3.9 3.9 0 0 1-3.8-4.2z"/>'),
]


def redes():
    a = "".join(f'<a href="{h}" target="_blank" rel="noopener" aria-label="{n} de {NAME}"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{d}</svg></a>' for n, h, d in REDES)
    return f'<nav class="redes" aria-label="Redes sociales">{a}</nav>'


def pie(slug=""):
    c = CONTACT
    zonas = ""
    if slug != "index.html" and globals().get("ZONAS"):
        zonas = "<div><h3>Zonas que atendemos</h3><ul>" + "".join(f'<li><a href="{z["slug"]}">{escape(z["nombre"])}</a></li>' for z in ZONAS) + "</ul></div>"
    cols = "".join(f'<li><a href="{h}">{escape(l)}</a></li>' for l, h, _ in NAV)
    return f"""<footer class="pie">
  <div class="contenedor">
    <div class="pie-grid">
      <div>
        <img src="images/logo-blanco.png" alt="{NAME} · {TAGLINE}" width="681" height="181">
        <p>Empoderando a la comunidad local a través de la fabricación digital, la educación, la innovación y el emprendimiento.</p>
      </div>
      <div><h3>Explora</h3><ul><li><a href="index.html">Inicio</a></li>{cols}</ul></div>
      <div><h3>Servicios</h3><ul>
        {"".join(f'<li><a href="{v[0]}">{escape(k)}</a></li>' for k, v in SEO_SERV.items())}
        <li><a href="innovacion-y-emprendimiento.html">Innovación y emprendimiento</a></li>
        <li><a href="contacto.html">Solicitar cotización</a></li>
      </ul></div>
      {zonas}
      <div><h3>Contacto</h3><ul>
        <li><a href="mailto:{c['email']}">{c['email']}</a></li>
        <li><a href="{c['wa']}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp al {c['tel_label']}">{c['tel_label']} · WhatsApp</a></li>
        <li><a href="{c['maps']}" target="_blank" rel="noopener">{escape(c['address'])}</a></li>
      </ul></div>
      <div class="pie-mapa"><iframe src="{MAPA}" title="Mapa de ubicación de Fabjardin" style="border:0;" allowfullscreen="" loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
    </div>
    <div class="legal">
      <span>© <span id="anio">2026</span> {NAME.upper()}. Todos los derechos reservados.</span>
      {redes()}
      <nav aria-label="Legal"><a href="politica-de-privacidad.html">Aviso de privacidad</a><a href="terminos-de-los-servicios.html">Términos de los servicios</a></nav>
    </div>
  </div>
</footer>"""


import json as _json
import time as _time
import re as _re
import hashlib as _hl
def _version():
    h = _hl.md5()
    for r in ("css/styles.css", "js/main.js", "js/config.js"):
        try:
            h.update(open(os.path.join(ROOT, r), "rb").read())
        except OSError:
            pass
    return h.hexdigest()[:10]
VERSION = _version()


def jsonld(slug, titulo, desc, cuerpo=""):
    """Datos estructurados: negocio local en todas las páginas y Service en las de servicio."""
    org = {
        "@type": "LocalBusiness", "@id": f"{SITE_URL}/#negocio",
        "name": NAME, "alternateName": f"{NAME} · {TAGLINE}", "description": "Fab Lab y centro de innovación en Chalco: fabricación digital, educación, innovación y emprendimiento.",
        "url": f"{SITE_URL}/", "logo": f"{SITE_URL}/images/logo.png", "image": f"{SITE_URL}/images/og-fabjardin.png",
        "telephone": CONTACT["tel_href"], "email": CONTACT["email"],
        "address": {"@type": "PostalAddress", "streetAddress": "C. 5 de Febrero No. 23, Col. La Bomba", "postalCode": "56600",
                    "addressLocality": "Chalco de Díaz Covarrubias", "addressRegion": "Estado de México", "addressCountry": "MX"},
        "geo": {"@type": "GeoCoordinates", "latitude": 19.268692, "longitude": -98.893862},
        "hasMap": CONTACT["maps"], "areaServed": {"@type": "AdministrativeArea", "name": "Chalco y Región Volcanes, Estado de México"},
        "sameAs": [h for _, h, _ in REDES] + [FABLAB_PERFIL, CONTACT["maps"]],
    }
    org["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": "Servicios de fabricación digital", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": v[3], "url": f"{SITE_URL}/{v[0]}"}}
        for v in globals().get("SEO_SERV", {}).values()]}
    datos = [dict(org, **{"@context": "https://schema.org"})]
    if slug == "index.html":
        datos.append({"@context": "https://schema.org", "@type": "WebSite", "@id": f"{SITE_URL}/#sitio", "url": f"{SITE_URL}/",
                      "name": NAME, "inLanguage": "es-MX", "publisher": {"@id": f"{SITE_URL}/#negocio"}})
    for ev in globals().get("EVENTOS_POR_SLUG", {}).get(slug, []):
        datos.append(dict(ev, **{"@context": "https://schema.org"}))
    if slug in globals().get("FAQ_POR_SLUG", {}):
        datos.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ_POR_SLUG[slug]]})
    m = _re.search(r'<div class="migas">(.*?)</div>', cuerpo, _re.S)
    if m:
        items = [{"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{SITE_URL}/"}]
        for parte in m.group(1).split(" / ")[1:]:
            nombre = _re.sub(r"<[^>]+>", "", parte).strip()
            h = _re.search(r'href="([^"]+)"', parte)
            it = {"@type": "ListItem", "position": len(items) + 1, "name": nombre}
            if h:
                it["item"] = f"{SITE_URL}/{h.group(1)}"
            items.append(it)
        items[-1]["item"] = f"{SITE_URL}/{slug}"
        datos.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    if slug in globals().get("SERV_SLUGS", ()):
        datos.append({"@context": "https://schema.org", "@type": "Service", "name": titulo, "description": desc,
                      "url": f"{SITE_URL}/{slug}", "provider": {"@id": f"{SITE_URL}/#negocio"},
                      "areaServed": {"@type": "City", "name": "Chalco, Estado de México"}})
    return "".join(f'<script type="application/ld+json">{_json.dumps(d, ensure_ascii=False)}</script>\n' for d in datos)


# Títulos SEO (<title>, og:title): 50-60 caracteres, palabra clave primero y marca al final
SEO_TITULOS = {
    "index.html": "Fabjardin | Fab Lab y Centro de Innovación en Chalco",
    "nosotros.html": "Quiénes somos | Fabjardin, centro de innovación en Chalco",
    "laboratorio.html": "Corte láser, impresión 3D y CNC en Chalco | Fabjardin",
    "innovacion-y-emprendimiento.html": "Innovación y emprendimiento en Chalco | Fabjardin",
    "educacion.html": "Talleres y cursos de tecnología en Chalco | Fabjardin",
    "comunidad.html": "Comunidad, eventos y noticias | Fabjardin Chalco",
    "contacto.html": "Cotiza tu proyecto de fabricación digital | Fabjardin",
    "politica-de-privacidad.html": "Aviso de privacidad | Fabjardin",
    "terminos-de-los-servicios.html": "Términos de los servicios | Fabjardin",
}


def pagina(slug, titulo, desc, cuerpo, noindex=False):
    full = SEO_TITULOS.get(slug) or globals().get("SEO_TITULOS_SERV", {}).get(slug) or f"{titulo} · {NAME}"
    url = f"{SITE_URL}/" + ("" if slug == "index.html" else slug)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    ld = "" if noindex else jsonld(slug, titulo, desc, cuerpo)
    return f"""<!doctype html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#2f4156">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_MX">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{escape(full)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/{OG_POR_SLUG.get(slug, "images/og-fabjardin.png")}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="images/favicon.png">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<link rel="preload" href="fonts/display-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/body-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/styles.css?v={VERSION}">
{ld}</head>
<body data-tono="{TONOS.get(slug.replace(".html", ""), "lima")}">
<a class="saltar" href="#contenido">Saltar al contenido</a>
{cabecera("laboratorio.html" if slug in globals().get("SERV_SLUGS", ()) else slug)}
<main id="contenido">
{cuerpo.replace("<!--MOSAICO-->", mosaico(slug))}
</main>
{pie(slug)}
<a class="wa-flotante" href="{CONTACT["wa"]}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{WA_ICONO}<span>WhatsApp</span></a>
<script src="js/config.js?v={VERSION}"></script>
<script src="js/main.js?v={VERSION}"></script>
</body>
</html>
"""


def panal_svg(color="#2f4156", op=".10"):
    """Panal de la cama de corte láser como mosaico sin costuras."""
    r = 20.0
    w, h = math.sqrt(3) * r, 3 * r

    def hexa(cx, cy):
        pts = [(cx + r * math.cos(math.radians(-90 + 60 * k)), cy + r * math.sin(math.radians(-90 + 60 * k))) for k in range(6)]
        return "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + "Z"
    d = " ".join([hexa(w / 2, r), hexa(0, r + 1.5 * r), hexa(w, r + 1.5 * r)])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.3f} {h:.1f}" width="{w:.3f}" height="{h:.1f}">'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="1"/></svg>')


def hero_int(titulo, entrada, migas, lineal=False, html=False, extra=""):
    trail = '<a href="index.html">Inicio</a>' + "".join(f" / {m}" for m in migas)
    return f"""<section class="hero-int{" hero-int--lineal" if lineal else ""}{" hero-int--frase" if html else ""}">
  <div class="contenedor">
    <div class="texto-hero">
      <div class="migas">{trail}</div>
      {titulo if html else f"<h1>{escape(titulo)}</h1>"}
      {entrada if html else (f'<p class="entrada">{escape(entrada)}</p>' if entrada else "")}
    </div>
    {"" if lineal else "<!--MOSAICO-->"}
  </div>
</section>"""


def bloque(fondo, contenido, ident=""):
    i = f' id="{ident}"' if ident else ""
    return f'<section class="bloque bloque--{fondo}"{i}><div class="contenedor">{contenido}</div></section>'


def cabeza(titulo, texto="", sola=False):
    p = f"<p>{escape(texto)}</p>" if texto else ""
    clase = " cabeza--sola" if (sola or not texto) else ""
    return f'<div class="cabeza{clase}"><h2>{escape(titulo)}</h2>{p}</div>'


def filas(items):
    return '<div class="filas">' + "".join(f'<div class="fila"><span class="num">{i:02d}</span><h3>{escape(t)}</h3><p>{escape(d)}</p></div>' for i, (t, d) in enumerate(items, 1)) + "</div>"


def pasos(items):
    return '<ol class="pasos">' + "".join(f"<li><h3>{escape(t)}</h3><p>{escape(d)}</p></li>" for t, d in items) + "</ol>"


def puntos(items):
    return '<ul class="puntos">' + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul>"


def panel(titulo, texto, etiqueta, href):
    return (f'<aside class="panel"><h3>{escape(titulo)}</h3><p>{escape(texto)}</p>'
            f'<a class="boton boton--claro" href="{href}">{escape(etiqueta)}</a></aside>')


def llamado(titulo="¿Tienes una idea o un proyecto?", texto="Cuéntanos qué necesitas y te respondemos con la mejor solución.",
            etiqueta="Solicita tu cotización", href="contacto.html"):
    return f"""<section class="llamado"><div class="contenedor"><div class="caja">
  <div><h2>{escape(titulo)}</h2>{"<p>"+escape(texto)+"</p>" if texto else ""}</div>
  <a class="boton boton--lima" href="{href}"{' target="_blank" rel="noopener"' if href.startswith("http") else ""}>{escape(etiqueta)}</a>
</div></div></section>"""


def visores():
    """Informe de actividades (flipbook interactivo) y documento de menciones, ambos incrustados."""
    return f"""<div class="visores">
  <article class="visor">
    <h3>Informe de actividades</h3>
    <div class="marco"><iframe src="{IMPACT_EMBED}" title="Informe de actividades de Fabjardin" loading="lazy" allowfullscreen allow="fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
    <a class="boton boton--lima boton--chico" href="{IMPACT_REPORT}" target="_blank" rel="noopener">Abrir en pantalla completa</a>
  </article>
  <article class="visor">
    <h3>Informes, artículos y publicaciones donde nos mencionan</h3>
    <div class="marco"><iframe src="{MENCIONES_EMBED}" title="Informes, artículos y publicaciones donde nos hacen mención" loading="lazy" allow="fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
    <a class="boton boton--lima boton--chico" href="{MENCIONES_VER}" target="_blank" rel="noopener">Abrir el documento</a>
  </article>
</div>"""


def impacto_frase():
    cifras = [(2200, "Proyectos"), (150, "Emprendedores"), (15, "Formaciones"), (20, "Colaboraciones con instituciones")]
    items = "".join(f'<li><b data-meta="{n}">+{n:,}</b><span>{escape(t)}</span></li>' for n, t in cifras)
    return f'<ul class="impacto-num" aria-label="Nuestro impacto en cifras">{items}</ul>'


# --------------------------------------------------------------------------
# Páginas
# --------------------------------------------------------------------------
PAGES = {}


def page(slug, titulo, desc, cuerpo, noindex=False):
    PAGES[slug] = (titulo, desc, cuerpo, noindex)


def tile(archivo, forma, etiqueta, color, pos="50% 50%"):
    img = foto(f"images/servicios/{archivo}.webp", etiqueta)
    if img:
        img = img.replace("<img", f'<img style="object-position:{pos}"', 1).replace('loading="lazy"', 'loading="eager"')
    return f'<div class="tile {forma} t-{color}"><span class="et">{escape(etiqueta)}</span>{img}</div>'


def marca_tile(paths, animada):
    ident = ' id="pieza"' if animada else ""
    rayo = '<circle id="rayo" class="rayo" r="7" cx="256" cy="256"/>' if animada else ""
    return (f'<div class="tile circulo t-lima t-marca"><svg viewBox="0 0 512 512"><path{ident} class="pieza" fill-rule="evenodd" d="{paths}"/>{rayo}</svg></div>')


COLUMNA_A = [("corte-laser-co2", "rect", "Corte láser", "cian", "50% 60%"), ("impresion-3d-resina", "circulo", "Resina 3D", "coral", "50% 40%"),
             ("router-cnc", "rect", "Router CNC", "sol", "50% 30%"), ("prensas-de-calor", "circulo", "Prensas de calor", "lila", "45% 50%"),
             ("asesoria-y-diseno", "rect", "Asesoría y diseño", "azul", "50% 50%")]
COLUMNA_B = [("escaner-3d", "rect", "Escáner 3D", "lila", "40% 50%"), ("impresion-3d-filamento", "circulo", "Impresión 3D", "sol", "45% 55%"),
             ("circuitos", "rect", "Circuitos", "coral", "55% 50%"), ("grabado-laser-uv", "circulo", "Grabado UV", "cian", "50% 60%"),
             ("corte-de-vinil", "rect", "Corte de vinil", "azul", "50% 50%")]


def columna(items, marca=None):
    return "".join(tile(*t) for t in items) if marca is None else marca + "".join(tile(*t) for t in items)



# --------------------------------------------------------------------------
# Asistente interactivo de la portada: ¿qué necesitas y podemos hacerlo?
# --------------------------------------------------------------------------
def _maq(nombre):
    t, u = next((t, u) for m, t, u in HOJA if m == nombre)
    return {"m": nombre, "con": t, "para": u, "cot": cot(nombre)}


def _fab(titulo, texto, maquinas):
    return {"res": {"si": "Sí, lo hacemos aquí", "titulo": titulo, "texto": texto, "items": [_maq(m) for m in maquinas],
                    "ctas": [{"l": "Cotizar mi proyecto", "h": cot(maquinas[0])}, {"l": "Hablar por WhatsApp", "h": "wa"}]}}


def _ruta(titulo, texto, ver, href, cotiza):
    return {"res": {"si": "Te ayudamos con esto", "titulo": titulo, "texto": texto, "items": [],
                    "ctas": [{"l": ver, "h": href}, {"l": "Pedir información", "h": cot(cotiza)}]}}


GUIA = {
    "q": "¿Qué quieres lograr?",
    "o": [
        {"t": "Fabricar algo", "d": "Una pieza, un producto o un regalo", "n": {
            "q": "¿Qué quieres hacer?",
            "o": [
                {"t": "Cortar o grabar madera, acrílico, cuero, cartón o papel", **_fab("Corte láser CO2", "Ideal para maquetas, cajas personalizadas, letreros y grabados.", ["Corte láser CO2"])},
                {"t": "Marcar metal, vidrio, cerámica o piezas industriales", **_fab("Grabado láser UV", "Para grabar metales desnudos y materiales delicados.", ["Grabado láser UV"])},
                {"t": "Estampar playeras, bolsas, tazas o termos", **_fab("Prensas de calor y corte de vinil", "Sublimación y vinil textil con presión y temperatura exactas.", ["Prensas de calor", "Corte de vinil"])},
                {"t": "Hacer stickers, rótulos o letreros de vinil", **_fab("Corte de vinil", "Para cortar vinil adhesivo, vinil textil y cobre adhesivo.", ["Corte de vinil"])},
                {"t": "Imprimir una pieza en 3D", **_fab("Impresión 3D", "Filamento para piezas funcionales y resina cuando necesitas detalle fino.", ["Impresión 3D de filamento", "Impresión 3D de resina"])},
                {"t": "Cortar muebles, tableros o piezas grandes", **_fab("Router CNC", "Para tableros completos y formatos grandes.", ["Router CNC"])},
                {"t": "Hacer algo con luces, motores o electrónica", **_fab("Circuitos", "Para integrar iluminación, electricidad o electrónica a tu proyecto.", ["Circuitos"])},
                {"t": "Copiar o digitalizar una pieza que ya existe", **_fab("Escáner 3D", "Captura el objeto real y lo convierte en un archivo digital editable.", ["Escáner 3D"])},
                {"t": "Tengo la idea, pero no sé cómo hacerla", **_fab("Asesoría y diseño", "Revisamos contigo tu proyecto y te sugerimos el mejor camino.", ["Asesoría y diseño"])},
            ]}},
        {"t": "Aprender haciendo", "d": "Talleres y capacitaciones intensivas", **_ruta("Educación en el taller", "Talleres, formaciones intensivas y programas para escuelas, empresas y nuestra comunidad.", "Ver talleres y programas", "educacion.html", "Educación / talleres")},
        {"t": "Impulsar mi idea o proyecto", "d": "Orientación para despegar, aunque no sepas por dónde", **_ruta("Impulsa tu proyecto", "Te ayudamos a despegar tu idea o proyecto, por sencillo que sea: orientación, asesoría, formación y comunidad.", "Ver cómo te acompañamos", "innovacion-y-emprendimiento.html", "Innovación y emprendimiento")},
        {"t": "Aún no lo sé", "d": "Cuéntanos y te orientamos", "res": {"si": "Platiquemos", "titulo": "Cuéntanos en qué andas", "texto": "Describe tu idea y te decimos si podemos hacerla y con qué.", "items": [],
            "ctas": [{"l": "Escríbenos", "h": "contacto.html"}, {"l": "Hablar por WhatsApp", "h": "wa"}]}},
    ],
}


def guia():
    datos = json.dumps(GUIA, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section class="guia" id="asistente">
  <div class="contenedor"><div class="caja">
    <div class="guia-cab">
      <p class="sello">Asistente</p>
      <h2>¿Qué necesitas? Te decimos si podemos hacerlo, y con qué.</h2>
    </div>
    <div class="guia-app" id="guia-app" aria-live="polite">
      <noscript><p>Cuéntanos en qué andas desde la <a href="contacto.html">página de contacto</a>.</p></noscript>
    </div>
    <script type="application/json" id="guia-datos">{datos}</script>
  </div></div>
</section>"""


def home():
    paths = open(os.path.join(ROOT, "tools", "marca_paths.txt"), encoding="utf-8").read().replace("\n", " ")
    ejes = "".join(
        f'<a class="eje" href="{h}"><span class="n">{i:02d}</span>{foto("images/ejes/" + h.replace(".html", "") + ".webp", n, "eje-foto")}'
        f'<span class="nombre">{n}</span><p class="detalle">{escape(d)}</p><span class="ir">{FLECHA}</span></a>'
        for i, (n, h, d) in enumerate(EJES, 1))
    col_a = '<div class="grupo">' + columna(COLUMNA_A) + "</div>"
    col_b = '<div class="grupo">' + columna(COLUMNA_B, marca_tile(paths, True)) + "</div>"
    col_b2 = '<div class="grupo">' + columna(COLUMNA_B, marca_tile(paths, False)) + "</div>"
    manif = "".join(
        f"<p>{escape(t)}</p>" if isinstance(t, str) else
        f'<p>{escape(t[0])} <a class="mas" href="{t[1]}" target="_blank" rel="noopener">{escape(t[2])} {FLECHA}</a></p>'
        for t in MANIFIESTO)
    return f"""
<section class="hero">
  <div class="contenedor">
    <div class="hero-texto">
      <h1><span>Facilitamos y centralizamos la fabricación de tus proyectos,</span> <span class="acento">en un solo lugar.</span></h1>
      <p class="hero-p">Fabrica con nosotros, aprende en el taller o convierte tu idea en un negocio. Somos un centro de innovación y tecnologías creativas en Chalco.</p>
      <div class="fila-botones">
        <a class="boton boton--lima" href="contacto.html">Cuéntanos en qué andas</a>
        <a class="boton boton--borde-claro" href="laboratorio.html#equipamiento">Ver máquinas y materiales</a>
      </div>
    </div>
    <div class="collage" aria-hidden="true">
      <div class="col col-a"><div class="pista">{col_a}{col_a}</div></div>
      <div class="col col-b"><div class="pista">{col_b}{col_b2}</div></div>
    </div>
  </div>
</section>

<section class="ejes">
  <div class="contenedor">
    <h2>Un solo centro. Cuatro maneras de entrar.</h2>
    <div class="lista-ejes">{ejes}</div>
  </div>
</section>

{guia()}

<section class="manifiesto"><div class="contenedor">{manif}</div></section>

"""


page("index.html", TAGLINE,
     "Fab Lab y centro de innovación en Chalco, Estado de México: fabricación digital, corte láser, impresión 3D, emprendimiento, talleres y comunidad.",
     home())

# ---- Nosotros ----
PALABRAS_CENTRO = ["centro", "nodo", "hub", "punto", "espacio", "núcleo", "laboratorio", "ecosistema", "taller", "jardín"]
NOSOTROS_H1 = (
    '<h1 aria-label="Somos un centro donde creamos comunidad mediante proyectos creativos, tecnológicos, educativos y de emprendimiento.">'
    '<span class="ln1" aria-hidden="true">Somos un <span class="flash" data-palabras="' + ",".join(PALABRAS_CENTRO) + '">centro</span></span>'
    '<span class="ln2" aria-hidden="true">donde creamos comunidad mediante proyectos creativos, tecnológicos, educativos y de emprendimiento.</span></h1>')
NOSOTROS_TXT = (
    '<div class="entrada entrada--prosa">'
    '<p>Nacemos para ser un motor de transformación comunitaria y movilidad social, que usa la tecnología como herramienta para cerrar brechas.</p>'
    '<p>Nuestro propósito es empoderar a nuestra región mediante la innovación técnica, convirtiendo el conocimiento científico y de vanguardia en un bien público que impulsa:</p>'
    '<ul class="metas"><li>el progreso colectivo</li><li>la soberanía tecnológica</li><li>el desarrollo sostenible desde la base social</li></ul></div>')

ICONOS_DIF = [  # uno por diferencial, en el mismo orden
    '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
    '<path d="M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76Z"/><path d="m9 12 2 2 4-4"/>',
    '<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/>',
    '<path d="M21 4h-7M10 4H3M21 12h-9M8 12H3M21 20h-5M12 20H3M14 2v4M8 10v4M16 18v4"/>',
    '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
]


def diferenciales():
    out = "".join(
        f'<div class="dif"><span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONOS_DIF[i]}</svg></span>'
        f'<h3>{escape(t)}</h3><p>{escape(d)}</p></div>' for i, (t, d) in enumerate(DIFERENCIALES))
    return f'<div class="difs">{out}</div>'


ALIADOS = [  # (archivo, nombre) en images/aliados/
    ("codecu", "CODECU Atlazalpan, Centro Multidisciplinario"), ("diet", "DIET, Dirección de Incubación de Empresas Tecnológicas"),
    ("ipn", "Instituto Politécnico Nacional"), ("tuvch", "Tecnológico Universitario del Valle de Chalco"),
    ("cecytem", "CECYTEM, Colegio de Estudios Científicos y Tecnológicos del Estado de México"), ("tecnm", "Tecnológico Nacional de México"),
    ("ime", "Instituto Mexiquense del Emprendedor"), ("posible", "POSIBLE"),
]


def aliados():
    def pista(oculta):
        a = ' aria-hidden="true"' if oculta else ""
        return "".join(f'<li{a}><img src="images/aliados/{f}.svg" alt="{"" if oculta else escape(n)}" height="72" decoding="async"></li>' for f, n in ALIADOS)
    return (f'<section class="aliados" id="aliados" aria-label="Nuestros aliados"><div class="contenedor"><h2>Nuestros aliados</h2></div>'
            f'<div class="ali-carril"><ul class="ali-pista">{pista(False)}{pista(True)}</ul></div></section>')


page("nosotros.html", "Nosotros",
     "Conoce Fabjardin, centro de innovación y tecnologías creativas en Chalco: quiénes somos, nuestro impacto y nuestra red mundial de Fab Labs.",
     hero_int(NOSOTROS_H1, NOSOTROS_TXT, ["Nosotros"], lineal=True, html=True)
     + bloque("papel", cabeza("Misión y visión") + filas([
         ("Nuestra misión", "Empoderar a la comunidad facilitando el acceso a la fabricación digital y tecnologías de vanguardia, para transformar ideas en proyectos de alto impacto educativo, social y económico."),
         ("Visión", "Ser el nodo de referencia regional en innovación y creatividad, donde la colaboración y la tecnología se unen para impulsar el desarrollo sostenible y transformar el futuro de nuestras comunidades."),
     ]), "quienes-somos")
     + bloque("hoja", cabeza("Lo que nos hace diferentes") + diferenciales())
     + f'<section class="resultados" id="impacto"><div class="contenedor">{impacto_frase()}{visores()}</div></section>'
     + bloque("papel", f'''<div class="cabeza cabeza--sola cabeza--ancha"><h2>¿Qué es un FabLab?</h2>
  <p>Un FabLab (laboratorio de fabricación) es un espacio comunitario con herramientas de fabricación digital, como cortadoras láser, impresoras 3D, fresadoras CNC y electrónica, abierto para que cualquier persona aprenda y fabrique casi cualquier cosa. Nació a principios de los 2000 en el Center for Bits and Atoms del MIT y hoy es una red de más de 2,500 laboratorios en unos 125 países. Fabjardín forma parte de esa red y opera bajo sus estándares.</p></div>
  <div class="fila-botones"><a class="boton boton--lleno" href="{FABLAB_PERFIL}" target="_blank" rel="noopener">Fabjardín en la red FabLab</a>
  <a class="boton boton--borde" href="{FAB_MIT}" target="_blank" rel="noopener">Conoce la red</a></div>
  <p class="fuente">Fuente: <a href="https://news.mit.edu/2023/how-mits-fab-labs-scaled-around-world-0605" target="_blank" rel="noopener">MIT News, 2023</a></p>''', "red")
     + bloque("hoja", cabeza("Su impacto en la sociedad") + filas([
         ("Acceso para todas las personas", "Pone herramientas de fabricación digital al alcance de la comunidad, como una biblioteca de herramientas, sin necesidad de comprar maquinaria cara."),
         ("Educación que se aprende haciendo", "Del curso del MIT “How To Make (almost) Anything” nació la Fab Academy: formación práctica en la que se aprende fabricando."),
         ("Producción local", "Permite fabricar cerca de donde se necesita. Iniciativas como Fab City impulsan ciudades que producen lo que consumen."),
         ("Comunidad y oportunidades", "Fortalece capacidades locales, apoya a quienes emprenden y conecta a las personas con conocimiento y proyectos de todo el mundo."),
     ]), "impacto-social")
     + aliados()
     + llamado("¿Quieres trabajar en conjunto?", "", "Escríbenos", "contacto.html"))


# ---- Laboratorio ----
def equipamiento():
    """Lista de nombres; al pasar el cursor (o tocar) se muestra el detalle de cada equipo."""
    largo = {n: l for n, _, _, l in SERVICES}  # el detalle de cada servicio vive aquí
    datos = {m: (t, largo.get(m, u)) for m, t, u in HOJA}
    nombres = [n for n, _, _, _ in SERVICES]  # mismo orden y numeración que la matriz de servicios
    out = []
    for i, m in enumerate(nombres, 1):
        t, u = datos[m]
        out.append(
            f'<div class="eq"><button type="button" class="eq-b" id="eq-b{i}" aria-expanded="false" aria-controls="eq-p{i}">'
            f'<span class="num">{i:02d}</span><span class="eq-n">{escape(m)}</span>'
            f'<svg class="eq-f" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>'
            f'<div class="eq-p" id="eq-p{i}" role="region" aria-labelledby="eq-b{i}"><div class="eq-d"><h3>{escape(m)}</h3><dl>'
            f'<div><dt>Trabaja con</dt><dd>{escape(t)}</dd></div>'
            f'<div><dt>Sirve para</dt><dd>{escape(u)}</dd></div></dl>'
            f'</div></div></div>')
    return f'<div class="equipos" id="equipos" style="--n:{len(nombres)}">' + "".join(out) + "</div>"


# --------------------------------------------------------------------------
# Páginas de servicio (SEO): una por servicio, con palabra clave y materiales
# nombre -> (slug, título SEO, descripción, H1, introducción, materiales, usos)
# --------------------------------------------------------------------------
SEO_SERV = {
    "Corte láser CO2": ("corte-laser-chalco.html",
        "Corte láser en madera y acrílico en Chalco | Fabjardin",
        "Corte y grabado láser CO2 en Chalco: madera, MDF, acrílico, cartón y cuero. Hoja completa, entrega en 3 a 5 días y envíos. Cotiza tu proyecto.",
        "Corte y grabado láser en Chalco",
        "Cortamos y grabamos con láser CO2 tus diseños digitales en distintos materiales, desde una pieza única hasta hoja completa.",
        ["Madera, MDF y triplay", "Acrílico transparente y de colores", "Cartón y papel", "Cuero natural", "Textiles y fieltro", "Hule y espumas sin PVC", "Vidrio y piedra (solo grabado)"],
        ["Maquetas arquitectónicas", "Cajas personalizadas", "Grabado en cuero", "Joyería en acrílico"]),
    "Grabado láser UV": ("grabado-laser-uv-chalco.html",
        "Grabado láser UV en metal y vidrio en Chalco | Fabjardin",
        "Grabado láser UV en Chalco: metales, vidrio, cerámica y plásticos. Área de 8 × 8 cm por grabado, desde 1 pieza, entrega en 3 a 5 días y envíos.",
        "Grabado láser UV en Chalco",
        "El láser UV graba con precisión metales desnudos y materiales delicados, para marcar piezas de forma permanente.",
        ["Metales desnudos", "Vidrio y cristalería", "Cerámica", "Plásticos", "Componentes electrónicos"],
        ["Personalizar joyería", "Marcar códigos, logos o QR en herramientas y piezas industriales", "Grabar cristalería y cerámica"]),
    "Prensas de calor": ("sublimacion-y-estampado-chalco.html",
        "Sublimación de playeras y tazas en Chalco | Fabjardin",
        "Sublimación y vinil textil en Chalco: playeras, tazas, termos y mousepads. Plancha de 40 × 40 cm, desde 1 pieza, entrega en 3 a 5 días y envíos.",
        "Sublimación y estampado en Chalco",
        "Con prensas de calor personalizamos prendas y artículos mediante sublimación o vinil textil, con presión y temperatura exactas.",
        ["Playeras y prendas de poliéster", "Tazas", "Termos y vasos", "Mousepads y portavasos", "Bolsas y uniformes (vinil textil)"],
        ["Estampar playeras y bolsas", "Aplicar vinil textil en ropa deportiva", "Personalizar tazas, termos y mousepads"]),
    "Impresión 3D de filamento": ("impresion-3d-chalco.html",
        "Impresión 3D en Chalco: prototipos y piezas | Fabjardin",
        "Impresión 3D en filamento en Chalco: prototipos, repuestos y piezas técnicas hasta 35 × 35 × 35 cm. Desde 1 pieza, entrega en 3 a 5 días y envíos.",
        "Impresión 3D en Chalco",
        "Materializamos volúmenes y geometrías complejas con impresión 3D en plásticos de uso hobby y técnico.",
        ["PLA y PETG", "ABS y ASA", "Filamento flexible (TPU)", "Reforzados con fibra de carbono y nailon", "Policarbonato (PC)"],
        ["Prototipos rápidos", "Piezas de repuesto", "Figuras artísticas", "Maquetas", "Piezas funcionales"]),
    "Impresión 3D de resina": ("impresion-3d-resina-chalco.html",
        "Impresión 3D en resina y miniaturas en Chalco | Fabjardin",
        "Impresión 3D en resina en Chalco: miniaturas, joyería y modelismo con detalle fino. Piezas hasta 21 × 12 × 20 cm, desde 1 pieza y envíos.",
        "Impresión 3D en resina en Chalco",
        "La impresión en resina logra altísima resolución en piezas pequeñas y con mucho detalle.",
        ["Resina estándar y transparente", "Resina lavable en agua", "Resina tipo ABS y tenaz", "Resina flexible", "Resina calcinable para joyería"],
        ["Miniaturas", "Joyería", "Modelismo", "Piezas con detalles finos"]),
    "Router CNC": ("router-cnc-chalco.html",
        "Router CNC en madera, MDF y aluminio en Chalco | Fabjardin",
        "Router CNC en Chalco: corte y tallado 2.5D en cama de 122 × 244 cm, madera, MDF, aluminio y plásticos. Desde 1 pieza y con envíos.",
        "Router CNC en Chalco",
        "Cortamos tableros completos de 122 × 244 cm con router CNC para muebles, stands y piezas de gran formato.",
        ["Madera, MDF y triplay", "OSB y aglomerado", "Aluminio", "Acrílico, PVC y HDPE", "Plásticos de ingeniería", "Espumas rígidas"],
        ["Mobiliario: sillas, mesas y estanterías", "Stands para ferias", "Estructuras paramétricas", "Moldes grandes"]),
    "Corte de vinil": ("corte-de-vinil-chalco.html",
        "Corte de vinil, stickers y rotulación en Chalco | Fabjardin",
        "Corte de vinil en Chalco: adhesivo, textil, reflectante, papel y cobre adhesivo, hasta 60 cm de ancho. Desde 1 pieza, entrega en 3 a 5 días y envíos.",
        "Corte de vinil y rotulación en Chalco",
        "Cortamos vinil adhesivo, vinil textil y cobre adhesivo, y también dibujamos con bolígrafo en gran formato.",
        ["Vinil adhesivo y textil", "Vinil reflectante y esmerilado", "Cobre adhesivo", "Papel y cartulina", "Acetato, mylar y foami"],
        ["Stickers", "Rotulación de ventanas", "Vinil textil para estampar camisetas", "Circuitos flexibles de cobre"]),
    "Circuitos": ("letreros-neon-y-electronica-chalco.html",
        "Letreros neón y electrónica en Chalco | Fabjardin",
        "Letreros neón LED, logos iluminados y electrónica a medida en Chalco: PCB, Arduino, ESP32 y motores. Desde 1 pieza, 3 a 5 días y envíos.",
        "Letreros neón y electrónica en Chalco",
        "Complementamos tus proyectos con iluminación, electricidad o electrónica.",
        ["Neón LED flex", "Letras 3D iluminadas", "Logos en acrílico con LED", "PCB", "Arduino y ESP32", "Motores"],
        ["Iluminar un logo", "Construir letreros neón", "Dar movimiento a una maqueta o a una base de pastel", "Controlar luces y sensores con Arduino o ESP32"]),
    "Escáner 3D": ("escaner-3d-chalco.html",
        "Escaneo 3D en Chalco: piezas de 1 cm a 2 m | Fabjardin",
        "Escaneo 3D en Chalco con escáner portátil Creality Pika: objetos de 1 cm a 2 m, precisión de hasta 0.03 mm. Archivo editable STL, OBJ o PLY y fabricación.",
        "Escaneo 3D en Chalco",
        "Digitalizamos objetos reales con un escáner 3D portátil Creality Pika y los convertimos en un archivo digital editable, listo para modelar o fabricar.",
        ["Objetos desde 1 cm hasta 2 m", "Piezas rotas o antiguas", "Artesanías y figuras", "Partes del cuerpo (personalización médica)"],
        ["Crear el plano de una pieza rota o antigua para hacer un repuesto", "Digitalizar artesanías", "Personalización médica a partir de partes del cuerpo", "Copiar o mejorar una pieza que ya existe"]),
    "Asesoría y diseño": ("modelado-3d-y-cad-chalco.html",
        "Asesoría técnica y diseño de producto en Chalco | Fabjardin",
        "Asesoría técnica en Chalco para todo tu proyecto: de la idea al prototipo y la fabricación. Diseño, modelado 3D, CAD, vectorización, materiales y procesos.",
        "Asesoría técnica y diseño de producto en Chalco",
        "Más que máquinas: revisamos contigo tu proyecto y te acompañamos en todo el proceso, de la idea a la pieza terminada.",
        ["Tu idea", "Tus archivos", "Tu prototipo"],
        ["Asesoría técnica en todo el proceso", "Prototipado", "Modelado 3D y CAD", "Vectorización", "Consultoría para desarrollo de producto"]),
    "Mantenimiento de equipos": ("mantenimiento-impresoras-3d-y-laser-chalco.html",
        "Mantenimiento de impresoras 3D y láser en Chalco | Fabjardin",
        "Mantenimiento preventivo y correctivo de impresoras 3D y cortadoras láser en Chalco: limpieza, calibración, diagnóstico y reparación. Cotiza tu equipo.",
        "Mantenimiento de impresoras 3D y cortadoras láser en Chalco",
        "Mantenimiento preventivo y correctivo de impresoras 3D y cortadoras láser: limpieza, calibración, diagnóstico y reparación.",
        ["Impresoras 3D de filamento", "Impresoras 3D de resina", "Cortadoras láser CO2"],
        ["Mantenimiento preventivo", "Reparación de fallas (correctivo)", "Calibración y puesta a punto", "Asesoría para mejorar la calidad y la vida útil de tu equipo"]),
}
SERV_SLUGS = {v[0] for v in SEO_SERV.values()}


def servicios_lab():
    out = []
    for i, (nombre, archivo, corto, largo) in enumerate(SERVICES, 1):
        img = foto(f"images/servicios/{archivo}", nombre)
        clase = "servicio con-foto" if img else "servicio"
        out.append(f'<article class="{clase}"><div class="visual"><span class="n">{i:02d}</span>{img}</div>'
                   f'<div class="cuerpo"><h3><a class="serv-enlace" href="{SEO_SERV[nombre][0]}">{escape(nombre)}</a></h3><p class="corto">{escape(corto)}</p>'
                   f'</div></article>')
    return '<div class="lista-servicios">' + "".join(out) + "</div>"


page("laboratorio.html", "Laboratorio de fabricación digital",
     "Laboratorio de fabricación digital en Chalco: corte láser, grabado UV, impresión 3D, router CNC, corte de vinil, sublimación, electrónica y escáner 3D.",
     hero_int("Fabricación y herramientas digitales, en un solo lugar", "", ["Laboratorio"], lineal=True)
     + bloque("papel", cabeza("Servicios y tecnologías") + servicios_lab(), "servicios")
     + bloque("hoja", cabeza("Para qué sirve cada equipo") + equipamiento(), "equipamiento")
     + llamado("¿Aún no sabes por dónde iniciar? Conéctate con el equipo", "", "Escribir por WhatsApp", CONTACT["wa"]))


# Contenido ampliado por servicio (respuesta directa, materiales, proceso y preguntas frecuentes)
RAZON = "FABJARDÍN S.A.S. de C.V."
DIR = "C. 5 de Febrero No. 23, Col. La Bomba, Chalco de Díaz Covarrubias, Estado de México"
SERV_EXTRA = {
    "Corte láser CO2": {
        "resumen": ("En resumen",
            "Fabjardin ofrece corte y grabado láser CO2 en Chalco, Estado de México. Cortamos a hoja completa de material y aceptamos cualquier archivo vectorial (SVG, DXF, AI, PDF). "
            "Si todavía no tienes el diseño, lo vectorizamos y lo diseñamos contigo. La entrega típica es de 3 a 5 días, según la complejidad y la cantidad; el precio depende de cada proyecto. También hacemos envíos."),
        "grupos": [
            ("Cortamos y grabamos", ["Madera, MDF y triplay (MDF hasta 19 mm)", "Acrílico transparente y de colores (hasta 15 mm)", "Cartón y papel", "Cuero natural", "Textiles y fieltro", "Hule y espumas sin PVC", "Algunos plásticos, como PET y POM"]),
            ("Solo grabamos", ["Vidrio", "Piedra", "Metal anodizado o pintado"]),
            ("No procesamos", ["PVC y vinilos", "Piel sintética", "Fibra de vidrio", "Metales sin recubrir (para ellos tenemos grabado láser UV)"]),
        ],
        "nota": "El grosor máximo depende del material. Cortamos MDF de hasta 19 mm y acrílico de hasta 15 mm; los demás materiales se prueban. Cuéntanos qué material usarás y te confirmamos antes de cotizar. Si dudas de un material, pregúntanos: no cortamos nada que sea inseguro para la máquina o para ti.",
        "pasos": [
            ("Nos envías tu archivo o tu idea", "Acepta cualquier archivo vectorial (SVG, DXF, AI, PDF). Si no lo tienes, lo vectorizamos y diseñamos contigo."),
            ("Te cotizamos", "El precio depende del material, la cantidad y la complejidad del proyecto."),
            ("Cortamos y grabamos", "La entrega típica es de 3 a 5 días, según la complejidad y la cantidad."),
            ("Recibes tu pedido", "Lo recoges en nuestro taller en Chalco o te lo enviamos."),
        ],
        "faq": [
            ("¿Qué tamaño máximo de pieza pueden cortar?", "Cortamos a hoja completa de material."),
            ("¿Qué grosor pueden cortar?", "Depende del material. Cortamos MDF de hasta 19 mm y acrílico de hasta 15 mm. Los demás materiales los probamos; cuéntanos cuál usarás y te confirmamos."),
            ("¿Qué materiales se pueden cortar con láser CO2?", "Madera, MDF, triplay, acrílico, cartón, papel, cuero natural, textiles, hule y espumas sin PVC. El vidrio, la piedra y el metal anodizado o pintado solo se graban. No procesamos PVC, vinilos, piel sintética ni fibra de vidrio."),
            ("¿Qué archivos necesito para cortar?", "Cualquier archivo vectorial, como SVG, DXF, AI o PDF."),
            ("No tengo diseño, ¿pueden hacerlo?", "Sí. Vectorizamos tu imagen o logotipo y diseñamos la pieza contigo, desde una idea hasta el archivo listo para cortar."),
            ("¿Cuánto tarda mi pedido?", "De 3 a 5 días, según la complejidad y la cantidad del proyecto."),
            ("¿Cuánto cuesta el corte láser?", "Depende del proyecto: material, cantidad, complejidad y si necesita diseño. Cuéntanos tu idea y te enviamos una cotización."),
            ("¿Hacen envíos?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
            ("¿Dónde hacen corte láser en Chalco?", f"En nuestro laboratorio: {DIR}."),
        ],
    },
    "Grabado láser UV": {
        "resumen": ("En resumen",
            "Fabjardin ofrece grabado láser UV en Chalco, Estado de México. El láser UV marca de forma permanente metales, vidrio, cerámica y plásticos con mucha precisión y con mínima afectación por calor. "
            "El área máxima por grabado es de 8 × 8 cm, y los diseños más grandes se pueden dividir en secciones para cubrir más superficie. Trabajamos desde una sola pieza hasta series. "
            "Aceptamos cualquier archivo vectorial (SVG, DXF, AI, PDF) y, si no tienes diseño, lo vectorizamos y lo diseñamos contigo. La entrega típica es de 3 a 5 días, según la complejidad y la cantidad; el precio depende de cada proyecto. También hacemos envíos."),
        "grupos": [
            ("Graba muy bien", ["Vidrio y cristalería: vasos, botellas, espejos", "Cerámica y porcelana", "Metales: acero inoxidable, latón, cobre y aluminio anodizado o recubierto", "Plásticos: acrílico, ABS, policarbonato, polipropileno y polietileno"]),
            ("También graba", ["Cuero", "Madera, con marcado ligero", "Piedra", "Papel y cartón", "Tela", "Componentes electrónicos y circuitos"]),
            ("Qué tener en cuenta", ["Área de 8 × 8 cm por grabado; se puede seccionar el diseño para cubrir más superficie", "Marca la superficie: no corta ni graba en profundidad", "Los metales muy brillantes o pulidos pueden requerir una prueba", "Para cortar piezas gruesas usamos el láser CO2"]),
        ],
        "nota": "Cuéntanos qué material y qué pieza quieres grabar y te confirmamos antes de cotizar. Si dudas de un material, pregúntanos.",
        "pasos": [
            ("Nos envías tu archivo o tu idea", "Acepta cualquier archivo vectorial (SVG, DXF, AI, PDF). Si no lo tienes, lo vectorizamos y diseñamos contigo."),
            ("Te cotizamos", "El precio depende del material, la cantidad y la complejidad del proyecto. Trabajamos desde una pieza hasta series."),
            ("Grabamos", "La entrega típica es de 3 a 5 días, según la complejidad y la cantidad."),
            ("Recibes tu pedido", "Lo recoges en nuestro taller en Chalco o te lo enviamos."),
        ],
        "faq": [
            ("¿Qué tamaño máximo puede grabar el láser UV?", "El área máxima es de 8 × 8 cm por grabado. Si tu diseño es más grande, lo dividimos en secciones para trabajar una superficie mayor."),
            ("¿En qué materiales graba el láser UV?", "Vidrio, cerámica, metales (acero inoxidable, latón, cobre, aluminio anodizado o recubierto) y plásticos como acrílico, ABS, policarbonato, polipropileno y polietileno. También cuero, madera, piedra, papel, cartón y tela."),
            ("¿Qué diferencia hay entre el láser UV y el láser CO2?", "El láser UV marca la superficie con mucha precisión y poco calor, ideal para vidrio, cerámica, metales y plásticos. El láser CO2 corta y graba madera, acrílico, cartón, cuero y textiles."),
            ("¿Pueden grabar una sola pieza?", "Sí. Trabajamos desde una pieza hasta series."),
            ("¿Qué archivos necesito para grabar?", "Cualquier archivo vectorial, como SVG, DXF, AI o PDF."),
            ("No tengo diseño, ¿pueden hacerlo?", "Sí. Vectorizamos tu imagen o logotipo y diseñamos la pieza contigo, desde una idea hasta el archivo listo para grabar."),
            ("¿Cuánto tarda mi pedido?", "De 3 a 5 días, según la complejidad y la cantidad del proyecto."),
            ("¿Cuánto cuesta el grabado láser UV?", "Depende del proyecto: material, cantidad, complejidad y si necesita diseño. Cuéntanos tu idea y te enviamos una cotización."),
            ("¿Hacen envíos?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
            ("¿Dónde hacen grabado láser UV en Chalco?", f"En nuestro laboratorio: {DIR}."),
        ],
    },
    "Prensas de calor": {
        "resumen": ("En resumen",
            "Fabjardin ofrece sublimación y vinil textil en Chalco, Estado de México. Estampamos todo lo que se puede sublimar: playeras y prendas de poliéster, tazas, termos, mousepads y más, con una plancha de 40 × 40 cm y una plancha especial para tazas. "
            "Trabajamos desde una sola pieza hasta series, con diseños tuyos o nuestros: si no tienes diseño, lo diseñamos según tu necesidad. La entrega típica es de 3 a 5 días, según la complejidad y la cantidad; el precio depende de cada proyecto. También hacemos envíos."),
        "grupos": [
            ("Sublimamos", ["Playeras y prendas de poliéster", "Tazas, con plancha especial", "Termos y vasos con recubrimiento", "Mousepads y portavasos", "Llaveros y placas", "Fundas de celular, rompecabezas y otras piezas con recubrimiento para sublimar"]),
            ("Vinil textil", ["Playeras y sudaderas de algodón o mezclas", "Telas oscuras, donde la sublimación no se ve bien", "Ropa deportiva y uniformes", "Bolsas de tela"]),
            ("Qué tener en cuenta", ["Plancha de 40 × 40 cm para prendas y piezas planas, y plancha especial para tazas", "La sublimación funciona en poliéster y en superficies con recubrimiento; el algodón puro se estampa con vinil textil", "Los colores se ven mejor sobre fondos blancos o claros", "Desde 1 pieza hasta series"]),
        ],
        "titulo_mat": "Qué estampamos",
        "nota": "Cuéntanos qué pieza quieres estampar y te confirmamos qué técnica es la mejor antes de cotizar. Si dudas de un material, pregúntanos.",
        "pasos": [
            ("Nos cuentas qué quieres estampar", "Puedes traer tu diseño o lo diseñamos según tu necesidad. Aceptamos cualquier archivo vectorial (SVG, DXF, AI, PDF); si es una imagen o logotipo, lo vectorizamos contigo."),
            ("Te cotizamos", "El precio depende de la pieza, la técnica, la cantidad y si necesita diseño. Trabajamos desde una pieza hasta series."),
            ("Estampamos", "La entrega típica es de 3 a 5 días, según la complejidad y la cantidad."),
            ("Recibes tu pedido", "Lo recoges en nuestro taller en Chalco o te lo enviamos."),
        ],
        "faq": [
            ("¿Qué tamaño máximo pueden estampar?", "Nuestra plancha es de 40 × 40 cm. Para tazas usamos una plancha especial."),
            ("¿Qué se puede sublimar?", "Playeras y prendas de poliéster, tazas, termos, mousepads, portavasos, llaveros, placas y otras piezas con recubrimiento para sublimar. Estampamos todo lo sublimable."),
            ("¿Se puede estampar en algodón o en playeras oscuras?", "La sublimación no funciona bien en algodón puro ni en colores oscuros, porque la tinta es translúcida. Para esos casos usamos vinil textil."),
            ("¿Qué diferencia hay entre sublimación y vinil textil?", "En la sublimación la tinta se integra al poliéster o al recubrimiento mediante calor, ideal para diseños a todo color en telas claras y en tazas. El vinil textil es una lámina de color cortada y aplicada con calor; funciona en algodón y en telas oscuras, ideal para uno o pocos colores."),
            ("¿Pueden estampar una sola pieza?", "Sí. Trabajamos desde una pieza hasta series."),
            ("¿Pongo mi diseño o lo hacen ustedes?", "Como prefieras: usamos tu diseño, ponemos uno nuestro o lo diseñamos según tu necesidad."),
            ("¿Cuánto tarda mi pedido?", "De 3 a 5 días, según la complejidad y la cantidad del proyecto."),
            ("¿Cuánto cuesta la sublimación?", "Depende del proyecto: pieza, técnica, cantidad y si necesita diseño. Cuéntanos tu idea y te enviamos una cotización."),
            ("¿Hacen envíos?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
            ("¿Dónde hacen sublimación en Chalco?", f"En nuestro laboratorio: {DIR}."),
        ],
    },
    "Impresión 3D de filamento": {
        "resumen": ("En resumen",
            "Fabjardin ofrece impresión 3D en filamento en Chalco, Estado de México. Imprimimos piezas de hasta 35 × 35 × 35 cm en una sola pieza; las más grandes las segmentamos y las unimos. "
            "Contamos con varias impresoras y trabajamos materiales de uso general (PLA, PETG) y técnicos (ABS, ASA, nailon y fibra de carbono), desde una sola pieza hasta series. "
            "Si no tienes el modelo 3D, lo modelamos contigo o escaneamos el objeto. La entrega típica es de 3 a 5 días, según la complejidad y la cantidad; el precio depende de cada proyecto. También hacemos envíos."),
        "grupos": [
            ("Uso general", ["PLA: prototipos, figuras y maquetas", "PETG: piezas más resistentes", "Filamento flexible (TPU)"]),
            ("Materiales técnicos", ["ABS y ASA: resistencia al calor y a la intemperie", "PET", "PLA, nailon y PPA reforzados con fibra de carbono", "Policarbonato (PC)"]),
            ("Qué tener en cuenta", ["Hasta 35 × 35 × 35 cm en una sola pieza", "Piezas más grandes: las segmentamos y las unimos", "Varias impresoras: podemos fabricar varias piezas a la vez", "Desde 1 pieza hasta series", "Te recomendamos el material según el uso de tu pieza"]),
        ],
        "titulo_mat": "Qué materiales imprimimos",
        "nota": "Cuéntanos para qué usarás la pieza (resistencia, calor, exterior) y te recomendamos el material antes de cotizar. Si dudas, pregúntanos.",
        "pasos": [
            ("Nos envías tu modelo o tu idea", "Puedes traer tu modelo 3D (por ejemplo, en STL). Si no lo tienes, lo modelamos contigo o escaneamos el objeto."),
            ("Te cotizamos", "El precio depende del tamaño, el material, la cantidad y la complejidad. Trabajamos desde una pieza hasta series."),
            ("Imprimimos", "La entrega típica es de 3 a 5 días, según la complejidad y la cantidad."),
            ("Recibes tu pedido", "Lo recoges en nuestro taller en Chalco o te lo enviamos."),
        ],
        "faq": [
            ("¿Qué tamaño máximo pueden imprimir?", "Hasta 35 × 35 × 35 cm en una sola pieza. Para piezas más grandes, las segmentamos, las imprimimos por partes y las unimos."),
            ("¿Qué materiales pueden imprimir?", "PLA, PETG y filamento flexible (TPU), además de materiales técnicos como ABS, ASA, PET, nailon y PLA reforzados con fibra de carbono y policarbonato."),
            ("¿Qué material me conviene: PLA, PETG o ABS?", "El PLA es ideal para prototipos, figuras y maquetas. El PETG da piezas más resistentes. El ABS y el ASA aguantan mejor el calor y la intemperie; el ASA es la opción para exteriores. Te recomendamos según el uso de tu pieza."),
            ("¿Qué pasa si mi pieza es más grande de 35 cm?", "La dividimos en segmentos, imprimimos cada parte y las unimos para obtener la pieza completa."),
            ("¿Pueden imprimir una sola pieza?", "Sí. Trabajamos desde una pieza hasta series."),
            ("¿Qué archivo necesito para imprimir?", "Un modelo 3D en un formato común, como STL. Si no lo tienes, lo modelamos contigo o escaneamos el objeto."),
            ("¿Cuánto tarda mi pedido?", "De 3 a 5 días, según la complejidad y la cantidad del proyecto."),
            ("¿Cuánto cuesta la impresión 3D?", "Depende del proyecto: tamaño, material, cantidad y complejidad. Cuéntanos tu idea y te enviamos una cotización."),
            ("¿Hacen envíos?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
            ("¿Dónde hacen impresión 3D en Chalco?", f"En nuestro laboratorio: {DIR}."),
        ],
    },
    "Impresión 3D de resina": {
        "resumen": ("En resumen",
            "Fabjardin ofrece impresión 3D de resina en Chalco, Estado de México. Imprimimos con una HALOT-X1 de pantalla 16K, con un detalle muy fino, piezas de hasta 21 × 12 × 20 cm y todas las resinas compatibles con la máquina: estándar, transparente, lavable en agua, tipo ABS, flexible y calcinable. "
            "Trabajamos desde una sola pieza hasta series. Si no tienes el modelo 3D, lo modelamos contigo o escaneamos el objeto. La entrega típica es de 3 a 5 días, según la complejidad y la cantidad; el precio depende de cada proyecto. También hacemos envíos."),
        "grupos": [
            ("Uso general", ["Estándar: figuras, prototipos y objetos decorativos", "Transparente: efecto cristal y piezas translúcidas", "Lavable en agua: limpieza más sencilla"]),
            ("Técnicas", ["Tipo ABS y tenaz: piezas más resistentes", "Flexible: acabado similar al caucho", "Calcinable: modelos para fundición en joyería"]),
            ("Qué tener en cuenta", ["Hasta 21 × 12 × 20 cm por pieza", "Capas finas, de 0.01 a 0.2 mm, para un detalle muy alto", "Ideal para miniaturas, joyería, modelismo y piezas pequeñas", "Desde 1 pieza hasta series"]),
        ],
        "titulo_mat": "Qué resinas imprimimos",
        "nota": "Trabajamos las resinas UV de 405 nm compatibles con nuestra impresora. Cuéntanos para qué usarás la pieza (detalle, resistencia, flexibilidad, fundición) y te recomendamos la resina antes de cotizar.",
        "pasos": [
            ("Nos envías tu modelo o tu idea", "Puedes traer tu modelo 3D (por ejemplo, en STL). Si no lo tienes, lo modelamos contigo o escaneamos el objeto."),
            ("Te cotizamos", "El precio depende del tamaño, la resina, la cantidad y la complejidad. Trabajamos desde una pieza hasta series."),
            ("Imprimimos", "La entrega típica es de 3 a 5 días, según la complejidad y la cantidad."),
            ("Recibes tu pedido", "Lo recoges en nuestro taller en Chalco o te lo enviamos."),
        ],
        "faq": [
            ("¿Qué tamaño máximo pueden imprimir en resina?", "Hasta 21 × 12 × 20 cm por pieza."),
            ("¿Qué resinas pueden imprimir?", "Todas las resinas UV de 405 nm compatibles con nuestra impresora: estándar, transparente, lavable en agua, tipo ABS o tenaz, flexible y calcinable para joyería."),
            ("¿Qué diferencia hay entre imprimir en resina y en filamento?", "La resina logra un detalle mucho más fino y una superficie lisa, ideal para miniaturas, joyería y piezas pequeñas. El filamento permite piezas más grandes y resistentes, como prototipos y repuestos."),
            ("¿Qué conviene imprimir en resina?", "Miniaturas, figuras, joyería, modelismo y piezas pequeñas con detalles finos."),
            ("¿Pueden imprimir modelos para fundición de joyería?", "Sí, con resina calcinable, que se evapora al fundir el metal."),
            ("¿Pueden imprimir una sola pieza?", "Sí. Trabajamos desde una pieza hasta series."),
            ("¿Qué archivo necesito para imprimir?", "Un modelo 3D en un formato común, como STL. Si no lo tienes, lo modelamos contigo o escaneamos el objeto."),
            ("¿Cuánto tarda mi pedido?", "De 3 a 5 días, según la complejidad y la cantidad del proyecto."),
            ("¿Cuánto cuesta la impresión 3D en resina?", "Depende del proyecto: tamaño, resina, cantidad y complejidad. Cuéntanos tu idea y te enviamos una cotización."),
            ("¿Hacen envíos?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
            ("¿Dónde hacen impresión 3D en resina en Chalco?", f"En nuestro laboratorio: {DIR}."),
        ],
    },
    "Router CNC": {
        "resumen": ("En resumen",
            "Fabjardin ofrece corte y fresado con router CNC en Chalco, Estado de México. Trabajamos con cama completa de 122 × 244 cm (hoja completa) y hasta 25 cm de altura en el eje Z, en madera, MDF, triplay, aluminio y plásticos. "
            "Además de cortar, hacemos tallado CNC en 2.5D: relieves, vaciados y grabados con profundidad. En madera cortamos tableros de hasta 25 mm, que es el grosor máximo al que se fabrican las hojas, y también material de mayor altura. Trabajamos desde una sola pieza hasta series. "
            "Aceptamos cualquier archivo vectorial (SVG, DXF, AI, PDF) y, si no tienes diseño, lo vectorizamos y lo diseñamos contigo. La entrega típica es de 3 a 5 días, según la complejidad y la cantidad; el precio depende de cada proyecto. También hacemos envíos."),
        "grupos": [
            ("Madera y tableros", ["Madera sólida", "MDF", "Triplay", "OSB", "Aglomerado y tableros de fibra"]),
            ("Aluminio, plásticos y espumas", ["Aluminio", "Acrílico", "PVC", "HDPE", "ABS y policarbonato", "Plásticos de ingeniería, como Delrin (POM)", "Espumas rígidas, como el poliestireno extruido"]),
            ("Qué tener en cuenta", ["Cama completa de 122 × 244 cm: cortamos la hoja completa", "Altura de trabajo: hasta 25 cm en el eje Z", "Madera: tableros de hasta 25 mm, el grosor máximo al que se fabrican las hojas, y también material de mayor altura", "Corte de piezas y tallado CNC en 2.5D: relieves, vaciados y grabado con profundidad", "Desde 1 pieza hasta series"]),
        ],
        "nota": "Cuéntanos qué material usarás y su grosor y te confirmamos antes de cotizar, sobre todo para aluminio y plásticos. Si dudas de un material, pregúntanos.",
        "pasos": [
            ("Nos envías tu archivo o tu idea", "Acepta cualquier archivo vectorial (SVG, DXF, AI, PDF). Si no lo tienes, lo vectorizamos y diseñamos contigo."),
            ("Te cotizamos", "El precio depende del material, el grosor, la cantidad y la complejidad del proyecto. Trabajamos desde una pieza hasta series."),
            ("Cortamos", "La entrega típica es de 3 a 5 días, según la complejidad y la cantidad."),
            ("Recibes tu pedido", "Lo recoges en nuestro taller en Chalco o te lo enviamos."),
        ],
        "faq": [
            ("¿Qué tamaño máximo pueden cortar con el router CNC?", "Trabajamos con cama completa de 122 × 244 cm, es decir, hoja completa."),
            ("¿Qué grosor de madera pueden cortar?", "Tableros de hasta 25 mm, que es el grosor máximo al que se fabrican las hojas. También cortamos material de mayor altura: nuestro router levanta hasta 25 cm en el eje Z. Cuéntanos tu material y lo confirmamos."),
            ("¿Qué altura máxima de material admite el router?", "El router CNC levanta hasta 25 cm de altura en el eje Z, por lo que podemos trabajar bloques y piezas gruesas, además de tableros."),
            ("¿Hacen tallado CNC en 2.5D?", "Sí. Además de cortar, hacemos tallado CNC en 2.5D: relieves, letras en bajorrelieve, vaciados y grabados con profundidad sobre madera y otros materiales."),
            ("¿Qué materiales pueden cortar con el router CNC?", "Madera sólida, MDF, triplay, OSB y aglomerado, además de aluminio y plásticos como acrílico, PVC, HDPE, ABS, policarbonato y Delrin, y espumas rígidas."),
            ("¿Pueden cortar aluminio?", "Sí, trabajamos aluminio y plásticos. Dinos el grosor de tu material y te confirmamos antes de cotizar."),
            ("¿Qué diferencia hay entre el router CNC y el corte láser?", "El router CNC corta con una fresa que retira material: permite piezas grandes, materiales más gruesos, vaciados y aluminio. El láser corta y graba con luz, y destaca en detalle fino sobre materiales delgados."),
            ("¿Qué se puede fabricar con router CNC?", "Mobiliario como sillas, mesas y estanterías, stands para ferias, estructuras paramétricas y moldes grandes."),
            ("¿Qué archivos necesito para cortar?", "Cualquier archivo vectorial, como SVG, DXF, AI o PDF."),
            ("No tengo diseño, ¿pueden hacerlo?", "Sí. Vectorizamos tu imagen o logotipo y diseñamos la pieza contigo, desde una idea hasta el archivo listo para cortar."),
            ("¿Cuánto tarda mi pedido?", "De 3 a 5 días, según la complejidad y la cantidad del proyecto."),
            ("¿Cuánto cuesta el corte con router CNC?", "Depende del proyecto: material, grosor, cantidad, complejidad y si necesita diseño. Cuéntanos tu idea y te enviamos una cotización."),
            ("¿Hacen envíos?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
            ("¿Dónde hacen corte con router CNC en Chalco?", f"En nuestro laboratorio: {DIR}."),
        ],
    },
    "Corte de vinil": {
        "resumen": ("En resumen",
            "Fabjardin ofrece corte de vinil, stickers y rotulación en Chalco, Estado de México. Nuestro plotter de corte trabaja con material de hasta 60 cm de ancho y corta vinil adhesivo, vinil textil (termotransferible), vinil reflectante, esmerilado, metalizado y holográfico, además de papel, cartulina, acetato, mylar, foami, imán delgado y cobre adhesivo para circuitos flexibles. "
            "También dibujamos con bolígrafo en gran formato. Trabajamos desde una sola pieza hasta series. Aceptamos cualquier archivo vectorial (SVG, DXF, AI, PDF) y, si no tienes diseño, lo vectorizamos y lo diseñamos contigo. "
            "La entrega típica es de 3 a 5 días, según la complejidad y la cantidad; el precio depende de cada proyecto. También hacemos envíos."),
        "grupos": [
            ("Vinil", ["Vinil adhesivo, para ventanas, rótulos, vehículos y superficies lisas", "Vinil textil o termotransferible, para camisetas, ropa deportiva y bolsas", "Vinil reflectante y fluorescente", "Vinil esmerilado, con efecto de vidrio", "Vinil metalizado (oro y plata) y holográfico", "Vinil para máscaras, stencils y sandblast"]),
            ("Papel, plásticos y otros", ["Papel y cartulina, para empaques, invitaciones y manualidades", "Papel adhesivo y etiquetas", "Cartoncillo y cartón delgado", "Acetato, mylar y láminas plásticas delgadas, para plantillas y stencils", "Foami (goma EVA) y fieltro", "Imán delgado", "Cobre adhesivo, para circuitos flexibles", "Plantillas para strass (rhinestones)"]),
            ("Qué tener en cuenta", ["Material de hasta 60 cm de ancho", "Un plotter corta materiales delgados; para piezas gruesas usamos láser o router CNC", "También dibujamos con bolígrafo en gran formato", "Si dudas de un material, lo probamos antes de cotizar", "Desde 1 pieza hasta series"]),
        ],
        "nota": "Un plotter de corte funciona con materiales delgados y flexibles. Si tienes un material distinto o dudas del grosor, cuéntanos y lo probamos antes de cotizar.",
        "pasos": [
            ("Nos envías tu archivo o tu idea", "Acepta cualquier archivo vectorial (SVG, DXF, AI, PDF). Si no lo tienes, lo vectorizamos y diseñamos contigo."),
            ("Te cotizamos", "El precio depende del material, el tamaño, la cantidad y la complejidad del proyecto. Trabajamos desde una pieza hasta series."),
            ("Cortamos", "La entrega típica es de 3 a 5 días, según la complejidad y la cantidad."),
            ("Recibes tu pedido", "Lo recoges en nuestro taller en Chalco o te lo enviamos."),
        ],
        "faq": [
            ("¿Qué ancho máximo pueden cortar?", "Nuestro plotter de corte trabaja con material de hasta 60 cm de ancho."),
            ("¿Qué materiales pueden cortar con el plotter?", "Vinil adhesivo, textil, reflectante, fluorescente, esmerilado, metalizado y holográfico; papel, cartulina, papel adhesivo, cartoncillo, acetato, mylar, foami, fieltro, imán delgado y cobre adhesivo."),
            ("¿Qué diferencia hay entre vinil adhesivo y vinil textil?", "El vinil adhesivo se pega sobre superficies lisas, como ventanas, rótulos o vehículos. El vinil textil se aplica con calor sobre tela, por ejemplo en camisetas, ropa deportiva y bolsas."),
            ("¿Pueden estampar mi playera con vinil textil?", "Sí. Cortamos el vinil textil y lo estampamos con nuestra plancha de calor de 40 × 40 cm."),
            ("¿Hacen rotulación de ventanas y stickers?", "Sí, cortamos stickers y rotulación para ventanas en vinil adhesivo, desde una pieza hasta series."),
            ("¿Pueden hacer plantillas y stencils?", "Sí, cortamos plantillas en acetato, mylar y vinil para pintar, grabar o proteger una superficie."),
            ("¿Cortan cobre adhesivo para circuitos?", "Sí, cortamos cobre adhesivo para hacer circuitos flexibles."),
            ("¿Pueden dibujar con bolígrafo en gran formato?", "Sí, además de cortar, el plotter dibuja con bolígrafo en gran formato."),
            ("¿Qué archivos necesito para cortar?", "Cualquier archivo vectorial, como SVG, DXF, AI o PDF."),
            ("No tengo diseño, ¿pueden hacerlo?", "Sí. Vectorizamos tu imagen o logotipo y diseñamos la pieza contigo, desde una idea hasta el archivo listo para cortar."),
            ("¿Qué pasa si mi material es grueso?", "El plotter corta materiales delgados. Para piezas más gruesas, como madera o acrílico, usamos el corte láser o el router CNC."),
            ("¿Cuánto tarda mi pedido?", "De 3 a 5 días, según la complejidad y la cantidad del proyecto."),
            ("¿Cuánto cuesta el corte de vinil?", "Depende del proyecto: material, tamaño, cantidad, complejidad y si necesita diseño. Cuéntanos tu idea y te enviamos una cotización."),
            ("¿Hacen envíos?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
            ("¿Dónde hacen corte de vinil en Chalco?", f"En nuestro laboratorio: {DIR}."),
        ],
    },
    "Circuitos": {
        "resumen": ("En resumen",
            "Fabjardin fabrica letreros de neón LED, letras 3D con iluminación y logos en acrílico con LED en Chalco, Estado de México, y desarrolla electrónica a medida: diseño y fabricación de PCB, proyectos con Arduino, ESP32 y otros microcontroladores, motores y movimiento, e iluminación LED con control. "
            "Hacemos letreros para interior y para exterior, y no tenemos un tamaño máximo: vemos la manera de fabricar el que necesitas. Integramos la electrónica a tus proyectos de corte láser, impresión 3D y router CNC. Trabajamos desde una sola pieza hasta series. Aceptamos cualquier archivo vectorial (SVG, DXF, AI, PDF) para tu logo y, si no tienes diseño, lo vectorizamos y lo diseñamos contigo. "
            "La entrega típica es de 3 a 5 días, según la complejidad y la cantidad; el precio depende de cada proyecto. También hacemos envíos."),
        "titulo_mat": "Qué fabricamos",
        "grupos": [
            ("Letreros y logos luminosos", ["Letreros de neón LED flex", "Letras 3D con iluminación", "Logos en acrílico con LED", "Iluminación para bases de pastel, vitrinas y maquetas"]),
            ("Electrónica a medida", ["Diseño y fabricación de PCB", "Arduino, ESP32 y otros microcontroladores", "Motores y movimiento: servos, motores a pasos y autómatas", "Iluminación LED y control: RGB, sensores y controladores"]),
            ("Qué tener en cuenta", ["Proyectos nuevos y a medida; reparación solo en ciertos casos", "Integramos la electrónica con piezas cortadas en láser, impresas en 3D o hechas en router CNC", "Letreros para interior y exterior", "Sin tamaño máximo: vemos la manera de fabricar el que necesitas", "Cuéntanos el tamaño, el lugar de uso y el diseño, y te cotizamos", "Desde 1 pieza hasta series"]),
        ],
        "nota": "Cuéntanos qué quieres iluminar o automatizar, dónde lo usarás y qué tamaño necesitas; te decimos qué solución conviene y te cotizamos.",
        "pasos": [
            ("Nos cuentas tu idea", "Envíanos tu logo, tu diseño o tu idea. Acepta cualquier archivo vectorial (SVG, DXF, AI, PDF); si no lo tienes, lo vectorizamos y diseñamos contigo."),
            ("Te cotizamos", "El precio depende del tamaño, los materiales, la electrónica, la cantidad y la complejidad. Trabajamos desde una pieza hasta series."),
            ("Fabricamos y probamos", "La entrega típica es de 3 a 5 días, según la complejidad y la cantidad. Probamos la electrónica antes de entregar."),
            ("Recibes tu pedido", "Lo recoges en nuestro taller en Chalco o te lo enviamos."),
        ],
        "faq": [
            ("¿Qué tipos de letreros neón hacen?", "Letreros de neón LED flex, letras 3D con iluminación y logos en acrílico con LED, a partir de tu logo o diseño."),
            ("¿El neón LED es lo mismo que el neón de vidrio?", "No. El neón LED usa tira flexible de silicón con LED y funciona con bajo voltaje, normalmente 12 o 24 V de corriente directa. El neón de vidrio es tubo con gas y alto voltaje. Nosotros trabajamos con neón LED."),
            ("¿Qué tamaño máximo de letrero pueden hacer?", "No tenemos un tamaño máximo: vemos la manera de fabricar el que necesitas. Cuéntanos las medidas y te decimos cómo lo resolvemos."),
            ("¿Los letreros sirven para exterior?", "Sí, hacemos letreros para interior y para exterior. Dinos dónde lo vas a instalar para elegir los materiales adecuados."),
            ("¿Pueden hacer un letrero con mi logo?", "Sí. Vectorizamos tu logo si hace falta, diseñamos el letrero y lo fabricamos con neón LED, letras 3D iluminadas o acrílico con LED."),
            ("¿Hacen diseño y fabricación de PCB?", "Sí, diseñamos y fabricamos circuitos impresos (PCB) para tu proyecto."),
            ("¿Programan Arduino y ESP32?", "Sí, desarrollamos proyectos con Arduino, ESP32 y otros microcontroladores, incluyendo sensores, control de luces y automatización."),
            ("¿Pueden agregar motores o movimiento a mi proyecto?", "Sí. Integramos motores y mecanismos para dar movimiento a una maqueta, un autómata, una exhibición o una base de pastel."),
            ("¿Pueden iluminar un producto o una maqueta?", "Sí, integramos iluminación LED con control de color, brillo y sensores."),
            ("¿Reparan equipos electrónicos?", "Trabajamos principalmente proyectos nuevos y a medida. La reparación la valoramos solo en ciertos casos; cuéntanos tu equipo y te decimos."),
            ("¿Qué archivos necesito para un letrero?", "Cualquier archivo vectorial, como SVG, DXF, AI o PDF. Si solo tienes una imagen, la vectorizamos."),
            ("¿Cuánto tarda mi pedido?", "Depende del proyecto; lo habitual es de 3 a 5 días, según la complejidad y la cantidad."),
            ("¿Cuánto cuesta un letrero neón o un proyecto de electrónica?", "Depende del proyecto: tamaño, materiales, electrónica, cantidad y diseño. Cuéntanos tu idea y te enviamos una cotización."),
            ("¿Hacen envíos?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
            ("¿Dónde hacen letreros neón y electrónica en Chalco?", f"En nuestro laboratorio: {DIR}."),
        ],
    },
    "Asesoría y diseño": {
        "resumen": ("En resumen",
            "Fabjardin ofrece asesoría técnica en Chalco, Estado de México, para acompañarte en todo el proceso de tu proyecto: desde la idea hasta la pieza terminada o el producto listo para fabricar en serie. "
            "Revisamos contigo qué quieres lograr, te recomendamos los materiales y los procesos más convenientes (corte láser, router CNC, impresión 3D, corte de vinil, electrónica y más), diseñamos o vectorizamos lo que haga falta, fabricamos prototipos y los probamos contigo hasta que funcionen. "
            "Te ayudamos con lo que necesites, desde una duda puntual hasta el desarrollo completo de un producto. Trabajamos desde una sola pieza hasta series. El alcance y el precio dependen de cada proyecto. También hacemos envíos."),
        "titulo_mat": "Cómo te asesoramos",
        "grupos": [
            ("Todo el proceso", ["Idea y definición: qué problema resuelves y para quién", "Diseño: modelado 3D, CAD y vectorización", "Selección de materiales y procesos de fabricación", "Prototipado rápido y pruebas", "Mejoras y ajustes del diseño", "Preparación para fabricar una pieza, un lote o una serie"]),
            ("En qué te ayudamos", ["Elegir el proceso adecuado: láser, router CNC, impresión 3D, vinil o una combinación", "Revisar tus archivos y dejarlos listos para fabricar", "Hacer más simple o más económico tu diseño", "Integrar iluminación, motores y electrónica", "Pasar de un prototipo a una serie", "Resolver cualquier duda técnica de tu proyecto"]),
            ("Qué tener en cuenta", ["Puedes llegar con una idea, un dibujo, un archivo o un prototipo", "Te acompañamos solo en la etapa que necesites o en todo el proceso", "Fabricamos en nuestro laboratorio: no tienes que buscar a otros proveedores", "Desde 1 pieza hasta series"]),
        ],
        "nota": "No necesitas llegar con un diseño terminado. Cuéntanos tu idea o tu problema y te decimos por dónde empezar.",
        "pasos": [
            ("Nos cuentas tu proyecto", "Puede ser una idea, un dibujo, un archivo o un prototipo. Revisamos contigo qué quieres lograr."),
            ("Definimos el mejor camino", "Te recomendamos materiales, procesos y alcance, y te cotizamos. El precio depende del proyecto."),
            ("Diseñamos, prototipamos y probamos", "Modelamos, vectorizamos y fabricamos prototipos; los probamos contigo y ajustamos el diseño."),
            ("Fabricamos y entregamos", "Producimos tu pieza, lote o serie en nuestro laboratorio. Lo recoges en Chalco o te lo enviamos."),
        ],
        "faq": [
            ("¿Qué incluye la asesoría técnica?", "Te acompañamos en todo el proceso de tu proyecto: definir la idea, diseñar, elegir materiales y procesos, prototipar, probar y fabricar. Puedes pedir solo la etapa que necesites."),
            ("¿Necesito tener un diseño para empezar?", "No. Puedes llegar con una idea, un dibujo, un archivo o un prototipo, y partimos de ahí."),
            ("¿Me ayudan a elegir el material y el proceso de fabricación?", "Sí. Según tu proyecto te recomendamos si conviene corte láser, router CNC, impresión 3D, corte de vinil o una combinación, y con qué material."),
            ("¿Hacen modelado 3D y CAD?", "Sí, modelamos en 3D y en CAD las piezas que necesites, y también vectorizamos logotipos e imágenes para corte y grabado."),
            ("¿Pueden hacer un prototipo de mi idea?", "Sí. Fabricamos prototipos en nuestro laboratorio, los probamos contigo y ajustamos el diseño hasta que funcione."),
            ("¿Pueden ayudarme a pasar de un prototipo a una serie?", "Sí. Te ayudamos a preparar el diseño, elegir el proceso y fabricar desde una pieza hasta series."),
            ("¿Integran electrónica en mi proyecto?", "Sí. Integramos iluminación, motores, sensores y electrónica con Arduino o ESP32 a tu diseño."),
            ("¿Revisan mis archivos antes de fabricar?", "Sí, revisamos tus archivos y los dejamos listos para fabricar. Aceptamos cualquier archivo vectorial (SVG, DXF, AI, PDF)."),
            ("¿Cuánto cuesta la asesoría?", "Depende del alcance del proyecto y de las etapas que necesites. Cuéntanos tu idea y te enviamos una cotización."),
            ("¿Cuánto tiempo toma?", "Depende del proyecto. Cuando se trata de fabricar, lo habitual es de 3 a 5 días según la complejidad y la cantidad."),
            ("¿Hacen envíos?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
            ("¿Dónde pueden asesorarme en Chalco?", f"En nuestro laboratorio: {DIR}."),
        ],
    },
    "Mantenimiento de equipos": {
        "resumen": ("En resumen",
            "Fabjardin ofrece mantenimiento preventivo y correctivo de impresoras 3D y cortadoras láser en Chalco, Estado de México. Limpiamos, revisamos, calibramos y reparamos impresoras 3D de filamento y de resina, y cortadoras láser, para que vuelvan a trabajar bien y duren más. "
            "Atendemos en nuestro laboratorio en Chalco y también a domicilio. Usamos este tipo de equipos a diario, por lo que conocemos sus fallas más comunes. Cuéntanos la marca, el modelo y la falla, y te decimos cómo atenderlo. El tiempo y el precio dependen del equipo y del trabajo."),
        "titulo_mat": "Qué incluye el mantenimiento",
        "grupos": [
            ("Preventivo en impresoras 3D", ["Limpieza general y de la boquilla", "Lubricación de guías y ejes", "Revisión de bandas, tensión y tornillería", "Nivelación y calibración de la cama", "Revisión de ventiladores y cableado", "En resina: limpieza de la cuba y de la pantalla"]),
            ("Preventivo en cortadoras láser", ["Limpieza y alineación de espejos y lente", "Revisión del enfriamiento", "Revisión de la extracción de humos", "Enfoque y calibración", "Revisión de correas, rieles y movimiento"]),
            ("Correctivo: diagnóstico y reparación", ["Obstrucciones y cambio de boquilla, hotend o extrusor", "Fallas de temperatura, cama caliente, motores o tarjeta", "Piezas con defectos de impresión o de corte", "Láser con poca potencia o que no corta bien", "Cambio de piezas desgastadas"]),
        ],
        "nota": "Atendemos en nuestro laboratorio y a domicilio. Cuéntanos la marca, el modelo y qué le pasa a tu equipo (con fotos o video si puedes) y te decimos cómo atenderlo.",
        "pasos": [
            ("Nos cuentas tu equipo y la falla", "Marca, modelo y síntoma. Las fotos o un video ayudan a adelantar el diagnóstico. Dinos si prefieres llevarlo al laboratorio o que vayamos a tu domicilio."),
            ("Diagnóstico y cotización", "Revisamos el equipo, en el laboratorio o a domicilio, y te decimos qué necesita y cuánto cuesta. El precio depende del equipo y del trabajo."),
            ("Mantenimiento o reparación", "Limpiamos, calibramos o reparamos según el caso. El tiempo depende del equipo y de la falla."),
            ("Pruebas y entrega", "Probamos el equipo antes de entregártelo para confirmar que trabaja bien."),
        ],
        "faq": [
            ("¿Qué es el mantenimiento preventivo?", "Es la revisión periódica de tu equipo antes de que falle: limpieza, lubricación, calibración y revisión de piezas, para evitar fallas y alargar su vida útil."),
            ("¿Qué es el mantenimiento correctivo?", "Es el diagnóstico y la reparación de un equipo que ya falla: por ejemplo, una impresora que no extruye o una cortadora láser que no corta bien."),
            ("¿Atienden en el laboratorio o a domicilio?", "Las dos cosas: puedes llevar tu equipo a nuestro laboratorio en Chalco o pedirnos que vayamos a tu domicilio. Cuéntanos dónde está tu equipo y lo coordinamos."),
            ("¿Qué equipos atienden?", "Impresoras 3D de filamento y de resina, y cortadoras láser CO2. Si tienes otro tipo de equipo, cuéntanos cuál es y vemos si podemos atenderlo."),
            ("¿De qué marcas?", "Cuéntanos la marca y el modelo de tu equipo y te decimos si podemos atenderlo."),
            ("¿Cada cuánto debo darle mantenimiento a mi impresora 3D o cortadora láser?", "Depende de cuánto la uses y del material con que trabajes. Un equipo de uso intensivo necesita revisiones más frecuentes; escríbenos y te recomendamos una frecuencia."),
            ("Mi impresora 3D imprime mal, ¿puede ser falta de mantenimiento?", "Sí. Capas irregulares, falta de adhesión u obstrucciones suelen venir de boquillas sucias, cama desnivelada o piezas desgastadas. Lo revisamos y lo corregimos."),
            ("Mi cortadora láser ya no corta bien, ¿qué puede ser?", "Puede ser suciedad en el lente o en los espejos, desalineación, falta de enfoque o problemas de enfriamiento. Lo diagnosticamos y lo corregimos."),
            ("¿Cuánto cuesta el mantenimiento?", "Depende del equipo, de su estado y del trabajo necesario. Cuéntanos tu caso y te cotizamos."),
            ("¿Cuánto tarda?", "Depende del equipo y de la falla. Al cotizar te damos un tiempo estimado."),
            ("¿Dónde están?", f"En {DIR}."),
        ],
    },
}
FAQ_POR_SLUG = {SEO_SERV[n][0]: e["faq"] for n, e in SERV_EXTRA.items()}
IE_SLUG = "innovacion-y-emprendimiento.html"
IE_EXTRA = {
    "Innovación y emprendimiento": {
        "resumen": ("En resumen",
            "Fabjardin es un centro de innovación en Chalco, Estado de México, que acompaña a estudiantes, personas con una idea, emprendedores, negocios y empresas. Ofrecemos orientación inicial, mentorías, talleres y formaciones prácticas, y colaboramos con escuelas y gobierno. "
            "Estamos desarrollando nuestro programa de incubación. Los servicios pueden tener costo, que definimos cuando conocemos lo que necesitas; en programas sociales y colaboraciones con instituciones a veces no cobramos. "
            "No importa si hoy no sabes por dónde empezar: cuéntanos tu idea y vemos el mejor camino."),
        "titulo_mat": "Qué ofrecemos",
        "grupos": [
            ("Para impulsar tu proyecto", ["Orientación inicial, aunque no sepas por dónde empezar", "Mentorías y asesoría para aterrizar tu idea", "Talleres y cursos prácticos", "Formaciones intensivas", "Incubación: programa en desarrollo"]),
            ("Para quién es", ["Estudiantes y jóvenes", "Personas con una idea o un proyecto", "Emprendedores y negocios que empiezan", "Empresas, según el caso y las necesidades", "Escuelas, instituciones y gobierno"]),
            ("Costos y colaboración", ["Los servicios pueden tener costo; lo definimos según lo que necesites", "En programas sociales, a veces no cobramos cuando existe colaboración", "Colaboramos con escuelas y gobierno para llevar talleres y formación a la comunidad"]),
        ],
        "nota": "Cada caso es distinto. Cuéntanos quién eres y qué necesitas, y te decimos qué opciones tienes y si tiene costo.",
        "pasos": [
            ("Nos cuentas tu idea", "Una primera conversación para entender tu proyecto o lo que necesita tu escuela, institución o empresa."),
            ("Definimos lo que necesitas", "Te decimos qué opciones hay: orientación, mentoría, taller o formación, y si tiene costo."),
            ("Te acompañamos", "Trabajamos contigo paso a paso: definir el problema, probar, mejorar y avanzar."),
            ("Damos seguimiento", "Seguimos en contacto y, si hace falta, te conectamos con el laboratorio para fabricar tus prototipos."),
        ],
        "faq": [
            ("¿Qué es Fabjardin y cómo apoya a emprendedores?", "Somos un centro de innovación y tecnologías creativas en Chalco. Orientamos, asesoramos y damos mentorías, talleres y formaciones a quienes quieren desarrollar una idea o proyecto."),
            ("¿Para quién son los servicios de innovación y emprendimiento?", "Para todos: estudiantes, personas con una idea, emprendedores, negocios que empiezan y empresas, según el caso y las necesidades."),
            ("No sé por dónde empezar, ¿pueden ayudarme?", "Sí. Empezamos con una conversación para entender tu idea y decirte cuál es el siguiente paso."),
            ("¿Dan mentorías?", "Sí, damos mentorías y asesoría para definir qué problema resuelve tu idea, probarla, mejorarla y avanzar paso a paso."),
            ("¿Qué talleres y formaciones ofrecen?", "Talleres y cursos prácticos, y formaciones intensivas sobre pensamiento de diseño, creatividad, innovación, emprendimiento y tecnologías creativas."),
            ("¿Tienen programa de incubación?", "Lo estamos desarrollando. Si te interesa, escríbenos y te avisamos."),
            ("¿Tiene costo?", "Los servicios pueden tener costo, que definimos según lo que necesites. En programas sociales, a veces no cobramos cuando existe colaboración."),
            ("¿Colaboran con escuelas y gobierno?", "Sí, colaboramos con escuelas e instituciones de gobierno para llevar talleres, formaciones y orientación a la comunidad."),
            ("Soy una escuela o una institución, ¿podemos colaborar?", "Sí. Cuéntanos qué necesitan y diseñamos una colaboración o un taller a la medida."),
            ("Tengo una empresa, ¿pueden apoyarme?", "Sí, trabajamos con empresas según el caso y las necesidades: capacitación, innovación y desarrollo de producto."),
            ("¿Pueden ayudarme a fabricar el prototipo de mi idea?", "Sí. Dentro de nuestro laboratorio hacemos corte láser, impresión 3D, router CNC y más, para que pruebes tu idea."),
            ("¿Dónde están?", f"En {DIR}."),
        ],
    },
}
FAQ_POR_SLUG[IE_SLUG] = IE_EXTRA["Innovación y emprendimiento"]["faq"]


def lead_resumen(nombre, por_defecto=""):
    """Las dos primeras frases del resumen, para el encabezado (respuesta directa arriba)."""
    e = SERV_EXTRA.get(nombre) or IE_EXTRA.get(nombre)
    if not e:
        return por_defecto
    frases = e["resumen"][1].split(". ")
    return ". ".join(frases[:2]).rstrip(".") + "."


def resumen_servicio(nombre):
    e = SERV_EXTRA.get(nombre) or IE_EXTRA.get(nombre)
    if not e:
        return ""
    t, txt = e["resumen"]
    return bloque("hoja", f'<div class="resumen"><h2>{escape(t)}</h2><p>{escape(txt)}</p></div>', "resumen")


def extra_servicio(nombre):
    e = SERV_EXTRA.get(nombre) or IE_EXTRA.get(nombre)
    if not e:
        return ""
    out = ""
    cards = "".join(f'<div class="mat-grupo mat-grupo--{i}"><h3>{escape(g)}</h3>{puntos(l)}</div>' for i, (g, l) in enumerate(e["grupos"], 1))
    out += bloque("papel", cabeza(e.get("titulo_mat", "Qué materiales trabajamos")) + f'<div class="mat-grupos">{cards}</div><p class="nota-mat">{escape(e["nota"])}</p>', "que-materiales")
    out += bloque("hoja", cabeza("Cómo trabajamos") + pasos(e["pasos"]), "proceso")
    fq = "".join(f'<details class="faq-item"><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in e["faq"])
    out += bloque("papel", cabeza("Preguntas frecuentes") + f'<div class="faq">{fq}</div>', "preguntas")
    return out


ALT_FOTO = {"Mantenimiento de equipos": "Mantenimiento preventivo y correctivo de impresora 3D en Chalco: técnico ajustando el cabezal de impresión"}
TIT_COL1 = {"Mantenimiento de equipos": "Equipos que atendemos"}
TIT_COL2 = {"Mantenimiento de equipos": "Qué ofrecemos"}


def pagina_servicio(nombre, i):
    slug, tit, desc, h1, intro, mats, usos = SEO_SERV[nombre]
    archivo = next((a for n, a, _, _ in SERVICES if n == nombre), "")
    otros = "".join(f'<li><a href="{SEO_SERV[n][0]}">{escape(n)}</a></li>' for n in SEO_SERV if n != nombre)
    page_slug_titles[slug] = tit
    page(slug, h1, desc,
         hero_int(h1, lead_resumen(nombre, intro), ['<a href="laboratorio.html">Laboratorio</a>', escape(nombre)], lineal=True)
         + bloque("papel", '<div class="serv-dos">' + (f'<figure class="serv-foto">{foto("images/servicios/" + archivo, ALT_FOTO.get(nombre, f"{h1}: {nombre} en el laboratorio de fabricación digital de Fabjardin"))}</figure>' if archivo else "")
                  + f'<div class="serv-col"><h2>{TIT_COL1.get(nombre, "Materiales con los que trabajamos")}</h2>' + puntos(mats)
                  + f'</div><div class="serv-col serv-col--2"><h2>{TIT_COL2.get(nombre, "Para qué sirve")}</h2>' + puntos(usos) + '</div></div>', "materiales")
         + extra_servicio(nombre)
         + bloque("papel", cabeza("Otros servicios del laboratorio") + f'<ul class="otros-serv">{otros}</ul>', "otros")
         + llamado("¿Cotizamos tu proyecto?", "", "Solicitar cotización", cot(nombre)))


page_slug_titles = {}
for _i, _n in enumerate(SEO_SERV, 1):
    pagina_servicio(_n, _i)
SEO_TITULOS_SERV = page_slug_titles

# ---- Páginas por zona (no se enlazan desde la portada; sí desde el pie y el sitemap) ----
ZONAS = [
    {"slug": "fab-lab-valle-de-chalco.html", "nombre": "Valle de Chalco Solidaridad",
     "title": "Fab Lab y fabricación digital en Valle de Chalco | Fabjardin",
     "desc": "Fabricación digital para Valle de Chalco Solidaridad: corte láser, vinil, sublimación e impresión 3D, a pocos minutos en Chalco. Desde 1 pieza y con envíos.",
     "h1": "Fabricación digital para Valle de Chalco Solidaridad",
     "intro": "Estamos en Chalco, junto a Valle de Chalco Solidaridad: fabricamos lo que tu negocio o proyecto necesita, desde una sola pieza.",
     "resumen": "Fabjardin es un laboratorio de fabricación digital en Chalco, Estado de México, que atiende a personas, negocios y escuelas de Valle de Chalco Solidaridad. Chalco y Valle de Chalco se comunican por la Avenida Solidaridad. Cortamos y grabamos con láser, cortamos vinil, estampamos con plancha de calor, imprimimos en 3D y mucho más.",
     "como_llegar": ["Estamos en Chalco de Díaz Covarrubias, el municipio vecino de Valle de Chalco Solidaridad.", "Chalco y Valle de Chalco se comunican por la Avenida Solidaridad.", f"Dirección: {DIR}.", "Si prefieres no venir, hacemos envíos."],
     "servicios": [("Corte de vinil", "Stickers, rotulación de vitrinas y vehículos, vinil textil para playeras."), ("Sublimación y prensas de calor", "Tazas, playeras y artículos personalizados para tu negocio."), ("Corte láser CO2", "Letreros, displays, empaques y piezas en MDF o acrílico."), ("Impresión 3D de filamento", "Prototipos y piezas funcionales.")],
     "faq": [("¿Qué tan cerca está Fabjardin de Valle de Chalco?", "Estamos en Chalco de Díaz Covarrubias, municipio vecino. Chalco y Valle de Chalco se comunican por la Avenida Solidaridad."),
             ("¿Hacen stickers y rotulación para negocios de Valle de Chalco?", "Sí, cortamos stickers, rotulación y vinil textil, desde una pieza hasta series."),
             ("¿Pueden personalizar tazas y playeras para mi negocio?", "Sí, con sublimación y plancha de calor de 40 × 40 cm, además de plancha para tazas."),
             ("¿Hacen envíos a Valle de Chalco?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
             ("¿Dan talleres en escuelas de Valle de Chalco?", "Colaboramos con escuelas e instituciones para llevar talleres y formación. Cuéntanos qué necesitan.")]},
    {"slug": "fab-lab-ixtapaluca.html", "nombre": "Ixtapaluca",
     "title": "Corte láser e impresión 3D cerca de Ixtapaluca | Fabjardin",
     "desc": "Fabricación digital para Ixtapaluca: corte láser, impresión 3D, router CNC y prototipos en Chalco, por la carretera México-Cuautla. Cotiza desde 1 pieza.",
     "h1": "Fabricación digital y prototipos para Ixtapaluca",
     "intro": "Si buscas corte láser, impresión 3D o prototipos cerca de Ixtapaluca, Fabjardin está en Chalco, sobre la ruta México-Cuautla.",
     "resumen": "Fabjardin es un laboratorio de fabricación digital en Chalco, Estado de México, que atiende a empresas, emprendedores, estudiantes y escuelas de Ixtapaluca. La carretera federal México-Cuautla comunica Ixtapaluca con Chalco. Fabricamos prototipos y piezas con corte láser, impresión 3D, router CNC y electrónica, y asesoramos el proyecto de principio a fin.",
     "como_llegar": ["Estamos en Chalco de Díaz Covarrubias, al sur de Ixtapaluca.", "Puedes llegar por la carretera federal México-Cuautla.", f"Dirección: {DIR}.", "Si prefieres no venir, hacemos envíos."],
     "servicios": [("Impresión 3D", "Prototipos, refacciones y piezas funcionales en filamento y en resina."), ("Corte láser CO2", "Piezas, empaques, maquetas y displays en MDF o acrílico."), ("Router CNC", "Muebles, stands y piezas grandes en tableros de hasta 122 × 244 cm."), ("Asesoría técnica", "Te acompañamos de la idea al prototipo y a la serie.")],
     "faq": [("¿Cómo llego a Fabjardin desde Ixtapaluca?", "Estamos en Chalco de Díaz Covarrubias, y la carretera federal México-Cuautla comunica Ixtapaluca con Chalco. Te compartimos la ubicación por Google Maps."),
             ("¿Hacen prototipos para empresas y emprendedores de Ixtapaluca?", "Sí. Fabricamos prototipos y series cortas con corte láser, impresión 3D, router CNC y electrónica, y te asesoramos en el proceso."),
             ("¿Imprimen en 3D piezas por encargo?", "Sí, imprimimos en filamento y en resina, desde una pieza hasta series."),
             ("¿Hacen envíos a Ixtapaluca?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
             ("¿Pueden colaborar con una escuela o institución de Ixtapaluca?", "Sí, colaboramos con escuelas y gobierno con talleres, formación y orientación para emprendedores.")]},
    {"slug": "fab-lab-amecameca.html", "nombre": "Amecameca",
     "title": "Fabricación digital para Amecameca y la región | Fabjardin",
     "desc": "Fabricación digital para Amecameca: router CNC, corte láser, letreros neón y talleres, a pocos kilómetros en Chalco. Cotiza desde 1 pieza; hacemos envíos.",
     "h1": "Fabricación digital para Amecameca y la región",
     "intro": "Fabjardin está en Chalco y atiende a Amecameca: muebles, letreros y piezas hechas a la medida, con envíos si no puedes venir.",
     "resumen": "Fabjardin es un laboratorio de fabricación digital en Chalco, Estado de México, que atiende a negocios, artesanos y escuelas de Amecameca y de la región. Desde Chalco se llega a Amecameca por la carretera México-Cuautla (MEX-115). Hacemos muebles y piezas grandes con router CNC, letreros de neón LED, corte y grabado láser, y damos talleres y mentorías.",
     "como_llegar": ["Estamos en Chalco de Díaz Covarrubias, rumbo a Amecameca por la carretera México-Cuautla (MEX-115).", f"Dirección: {DIR}.", "Si el viaje te queda lejos, hacemos envíos de tus piezas.", "Para talleres y formaciones podemos coordinarnos con tu escuela o institución."],
     "servicios": [("Router CNC", "Muebles, estantes y piezas de madera, con cama de 122 × 244 cm."), ("Letreros neón y electrónica", "Letreros LED para interior y exterior, y proyectos con Arduino o ESP32."), ("Corte y grabado láser", "Regalos, señalización y piezas personalizadas."), ("Talleres y mentorías", "Formación práctica para estudiantes y emprendedores.")],
     "faq": [("¿Atienden a clientes de Amecameca?", "Sí. Estamos en Chalco y atendemos a Amecameca y a la región, con envíos si prefieres no venir."),
             ("¿Pueden hacer muebles o piezas grandes para Amecameca?", "Sí, con el router CNC trabajamos hoja completa de 122 × 244 cm en madera, MDF, aluminio y plásticos."),
             ("¿Hacen letreros luminosos para negocios de Amecameca?", "Sí, hacemos letreros de neón LED, letras 3D iluminadas y logos en acrílico con LED, para interior y exterior."),
             ("¿Hacen envíos a Amecameca?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
             ("¿Dan talleres o mentorías para emprendedores de la región?", "Sí. Damos mentorías, talleres y formaciones, y colaboramos con escuelas y gobierno.")]},
    {"slug": "fab-lab-tlalmanalco.html", "nombre": "Tlalmanalco",
     "title": "Grabado láser y regalos personalizados en Tlalmanalco",
     "desc": "Fabricación digital para Tlalmanalco: grabado láser y UV, regalos personalizados, artesanías y piezas a medida, en Chalco. Desde 1 pieza y con envíos.",
     "h1": "Grabado, regalos personalizados y piezas a medida para Tlalmanalco",
     "intro": "Fabjardin está en Chalco y atiende a Tlalmanalco: grabado láser y UV, regalos y piezas hechas a la medida de tu proyecto.",
     "resumen": "Fabjardin es un laboratorio de fabricación digital en Chalco, Estado de México, que atiende a artesanos, negocios y escuelas de Tlalmanalco. Desde Chalco, la carretera México-Cuautla (MEX-115) lleva hacia Amecameca y pasa por la zona de Tlalmanalco. Grabamos con láser y con UV, personalizamos regalos, digitalizamos y reproducimos piezas, y fabricamos desde una sola pieza.",
     "como_llegar": ["Estamos en Chalco de Díaz Covarrubias, rumbo a Tlalmanalco por la carretera México-Cuautla (MEX-115).", f"Dirección: {DIR}.", "Si prefieres no venir, hacemos envíos.", "Te compartimos la ubicación por Google Maps."],
     "servicios": [("Grabado láser UV", "Marcado de alto detalle en vidrio, cerámica, metales, plásticos y cuero."), ("Corte y grabado láser CO2", "Regalos, cajas, displays y piezas en madera y acrílico."), ("Sublimación y prensas de calor", "Tazas, playeras y artículos personalizados."), ("Escáner y diseño", "Para reproducir piezas y artesanías: asesoría técnica y vectorización.")],
     "faq": [("¿Atienden a clientes de Tlalmanalco?", "Sí. Estamos en Chalco y atendemos a Tlalmanalco, con envíos si prefieres no venir."),
             ("¿Pueden grabar regalos personalizados?", "Sí, grabamos con láser y con UV en madera, acrílico, vidrio, cerámica, metales y más, desde una pieza."),
             ("¿Pueden ayudar a artesanos a reproducir o mejorar sus piezas?", "Sí. Te asesoramos, vectorizamos o diseñamos tu pieza y la fabricamos en nuestro laboratorio."),
             ("¿Hacen envíos a Tlalmanalco?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
             ("¿Cuánto tarda un pedido?", "Lo habitual es de 3 a 5 días, según la complejidad y la cantidad; el precio depende del proyecto.")]},
]
for _z in ZONAS:
    FAQ_POR_SLUG[_z["slug"]] = _z["faq"]
    _otros = "".join(f'<li><a href="{o["slug"]}">{escape(o["nombre"])}</a></li>' for o in ZONAS if o is not _z)
    _cards = "".join(f'<div class="mat-grupo mat-grupo--{i}"><h3>{escape(t)}</h3><p>{escape(d)}</p></div>' for i, (t, d) in enumerate(_z["servicios"], 1))
    _fq = "".join(f'<details class="faq-item"><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in _z["faq"])
    page(_z["slug"], _z["h1"], _z["desc"],
         hero_int(_z["h1"], _z["intro"], [escape(_z["nombre"])], lineal=True)
         + bloque("hoja", f'<div class="resumen"><h2>En resumen</h2><p>{escape(_z["resumen"])}</p></div>', "resumen")
         + bloque("papel", cabeza("Servicios para " + _z["nombre"]) + f'<div class="mat-grupos">{_cards}</div>', "servicios")
         + bloque("hoja", cabeza("Cómo llegar y cómo trabajamos") + puntos(_z["como_llegar"]), "como-llegar")
         + bloque("papel", cabeza("Preguntas frecuentes") + f'<div class="faq">{_fq}</div>', "preguntas")
         + bloque("hoja", cabeza("Otras zonas que atendemos") + f'<ul class="otros-serv">{_otros}</ul>', "otras-zonas")
         + llamado("¿Cotizamos tu proyecto?", "", "Solicitar cotización", cot()))
    page_slug_titles[_z["slug"]] = _z["title"]
SEO_TITULOS_SERV = page_slug_titles

# ---- Innovación ----
# ---- Innovación y emprendimiento (una sola sección) ----
def _svg(path):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{path}</svg>')


ICONOS_SERV = [
    '<circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/>',   # orientación
    '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',  # asesoría
    '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',   # formación
    '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',  # comunidad
]
SERV_IE = [
    ("Orientación inicial", "Una primera conversación para entender tu idea, aunque hoy no sepas por dónde empezar.",
     ["Conocemos tu idea o proyecto", "Te decimos qué sigue y por dónde empezar"], None),
    ("Asesoría y mentoría", "Acompañamiento para aterrizar tu idea y hacerla avanzar paso a paso.",
     ["Definir qué problema resuelve tu idea y para quién", "Pruebas y mejoras con lo que vas aprendiendo", "Seguimiento con el equipo"], None),
    ("Formación", "Aprende haciendo, con talleres y formaciones intensivas.",
     ["Talleres y cursos prácticos", "Formaciones intensivas", "Pensamiento de diseño, creatividad, innovación y emprendimiento"], None),
    ("Comunidad y colaboración", "Emprender es más fácil en compañía: conoce a otras personas que están creando.",
     ["Encuentros y jornadas abiertas", "Colaboraciones con instituciones que abren puertas a tu proyecto"], None),
]


def servicios_ie():
    out = ""
    for n, (t, d, items, link) in enumerate(SERV_IE, 1):
        li = "".join(f"<li>{escape(x)}</li>" for x in items)
        a = f'<a class="pil-link" href="{link[1]}">{escape(link[0])} {FLECHA}</a>' if link else ""
        out += (f'<article class="pil"><div class="pil-top"><span class="pil-n">{n:02d}</span><span class="ico">{_svg(ICONOS_SERV[n-1])}</span></div>'
                f'<h3>{escape(t)}</h3><p>{escape(d)}</p><ul class="pil-list">{li}</ul>{a}</article>')
    return f'<div class="pilares">{out}</div>'


def cifras_ie():
    cifras = [(150, "Emprendedores acompañados"), (20, "Colaboraciones con instituciones"), (15, "Formaciones")]
    items = "".join(f'<li><b data-meta="{n}">+{n:,}</b><span>{escape(t)}</span></li>' for n, t in cifras)
    return f'<ul class="impacto-num impacto-num--3" aria-label="Resultados">{items}</ul>'


PARA_TODOS = "Podemos ayudar a personas con una idea o un proyecto, a negocios que están empezando, a jóvenes con ganas de crear y a instituciones que quieren impulsar la innovación en su comunidad. Sin importar tu edad, tu experiencia ni el tamaño de tu idea."

# Evidencias de trabajo: carrusel (se agregan fotos a esta lista)
EVIDENCIAS = [
    ("images/evidencia/pnud-cuba.webp", "Visita del PNUD Cuba",
     "Visita a nuestras instalaciones e intercambio de experiencias sobre espacios de innovación con el Programa de las Naciones Unidas para el Desarrollo (PNUD) de Cuba.",
     "Equipo de Fabjardin y visitantes del PNUD Cuba frente al banner del centro"),
    ("images/evidencia/uiem.webp", "Visita de la Universidad Intercultural del Estado de México",
     "Visita de la Universidad Intercultural del Estado de México para crear proyectos orientados al manejo y aprovechamiento de residuos, impulsando su reinserción en circuitos económicos mediante la creatividad y la tecnología.",
     "Estudiantes de la Universidad Intercultural del Estado de México frente a Fabjardin mostrando sus piezas"),
    ("images/evidencia/cbt.webp", "Talleres con bachilleratos tecnológicos de la Región Volcanes",
     "Talleres sobre tecnologías creativas para diferentes Colegios de Bachillerato Tecnológico de la Región Volcanes, como complemento a su formación en carreras orientadas al diseño y la tecnología, mediante prácticas de observación y ejecución.",
     "Estudiantes de bachillerato tecnológico observando una máquina de corte láser durante un taller"),
    ("images/evidencia/cecytem.webp", "Visita de la Dirección General del CECYTEM",
     "Visita, recorrido y experiencia con la Dirección General del CECYTEM, el Colegio de Estudios Científicos y Tecnológicos del Estado de México.",
     "Directivos del CECYTEM recorriendo el laboratorio de Fabjardin"),
    ("images/evidencia/cecyt9.webp", "Jornadas de formación con el IPN",
     "Jornadas de formación en los Centros de Estudios Científicos y Tecnológicos (CECyT) del Instituto Politécnico Nacional, en colaboración con la Secretaría de Innovación e Integración Social.",
     "Cartel de la jornada en el CECyT 9: modelo de negocio, design thinking y curso de prototipado", "cartel"),
    ("images/evidencia/chinelos.webp", "Premio para las comparsas de chinelos de Juchitepec",
     "Desarrollo del premio para las comparsas de chinelos en Juchitepec, de la Secretaría de Cultura y Turismo del Estado de México.",
     "Premio en forma de figura de chinelo bajo una campana de cristal, con placa dorada", "cartel"),
]


# En la prensa: (medio, fecha, título, resumen, enlace)
PRENSA = [
    ("Amaqueme", "15 de diciembre de 2021",
     "Liderazgo: Fab-Lab naciente empresa de Chalco tiene el aval de la mejor universidad de América Latina",
     "El medio local reseña cómo nació Fabjardin en Chalco, su registro en la red internacional de Fab Labs del MIT y los cursos, asesorías y capacitaciones que ofrece al público.",
     "https://amaqueme.mx/liderazgo-fab-lab-naciente-empresa-de-chalco-tiene-el-aval-de-la-mejor-universidad-de-america-latina"),
    ("CENART · Gobierno de México", "28 de abril de 2023",
     "Maker Faire CDMX llega al Centro Nacional de las Artes para aportar innovación, diversión y creación",
     "Boletín del CENART sobre la primera edición de Maker Faire CDMX, el 12 y 13 de mayo de 2023, que incluye a Fabjardin entre los conferencistas y aliados del evento.",
     "https://cenart.gob.mx/2023/04/maker-faire-cdmx-llega-al-centro-nacional-de-las-artes-para-aportar-innovacion-diversion-y-creacion/"),
    ("Maker Faire", "2023",
     "Fabjardin en Maker Faire Ciudad de México 2023",
     "Hemos sido expositores en Maker Faire Ciudad de México en múltiples ediciones, incluida la de 2023, donde presentamos proyectos y talleres.",
     "https://makerfaire.com/yearbook/projects/fabjardin-2023/"),
    ("Instituto Politécnico Nacional", "Enero a septiembre de 2024",
     "Informe de labores del IPN: convenio e impacto del Itinerante FABLAB",
     "El informe de labores del IPN menciona la firma de convenio y el impacto del Itinerante FABLAB, nuestro laboratorio de fabricación digital móvil, con herramientas y talleres para estudiantes de nivel medio superior.",
     "https://www.ipn.mx/assets/files/coplaneval/docs/dii/informe_labores/informe-labores-eneroseptiembre-2024.pdf"),
]


def prensa():
    items = "".join(
        f'<article class="prensa-item"><p class="prensa-medio">{escape(m)}</p><p class="prensa-fecha">{escape(f)}</p><h4>{escape(t)}</h4><p class="prensa-desc">{escape(d)}</p>'
        f'<a class="pil-link" href="{u}" target="_blank" rel="noopener">Ver en {escape(m)} {FLECHA}</a></article>'
        for m, f, t, d, u in PRENSA)
    return f'<div class="prensa"><h3 class="prensa-tit">También hablan de nosotros</h3><div class="prensa-grid">{items}</div></div>'


def evidencias():
    sl = ""
    for i, (img, t, d, alt, *ex) in enumerate(EVIDENCIAS, 1):
        cl = " evi--cartel" if ex else ""
        sl += (f'<article class="evi{cl}" aria-roledescription="diapositiva" aria-label="{i} de {len(EVIDENCIAS)}">'
               f'<div class="evi-foto">{foto(img, alt)}</div>'
               f'<div class="evi-txt"><span class="evi-n">{i:02d}</span><h3>{escape(t)}</h3><p>{escape(d)}</p></div></article>')
    ctrl = ""
    if len(EVIDENCIAS) > 1:
        ctrl = ('<div class="evi-ctrl"><button type="button" class="evi-b" data-dir="-1" aria-label="Anterior">&#8592;</button>'
                '<span class="evi-cnt" aria-live="polite">1 / %d</span>'
                '<button type="button" class="evi-b" data-dir="1" aria-label="Siguiente">&#8594;</button></div>') % len(EVIDENCIAS)
    return (f'<div class="evis" role="region" aria-roledescription="carrusel" aria-label="Evidencias de trabajo">'
            f'<div class="evi-pista" tabindex="0">{sl}</div>{ctrl}</div>')


page("innovacion-y-emprendimiento.html", "Innovación y emprendimiento",
     "Innovación y emprendimiento en Chalco: orientación, mentorías, talleres y formación para estudiantes, emprendedores y empresas. Colaboramos con escuelas.",
     hero_int("Te ayudamos a despegar",
              "Somos el punto de apoyo para quienes quieren innovar o emprender en la región: personas con una idea, negocios que empiezan, jóvenes e instituciones.",
              ["Innovación y emprendimiento"], lineal=True)
     + resumen_servicio("Innovación y emprendimiento")
     + bloque("papel", cabeza("¿Para quién?", PARA_TODOS, sola=True), "para-quien")
     + bloque("hoja", cabeza("Servicios") + servicios_ie(), "servicios")
     + extra_servicio("Innovación y emprendimiento")
     + llamado("¿Iniciamos?", "", "Cuéntanos tu idea", cot("Innovación y emprendimiento")))

# ---- Educación ----
TEMAS = ["Diseño 3D y CAD", "Corte y grabado láser", "Impresión 3D", "Electrónica creativa", "Vectorización y diseño gráfico", "Personalización textil",
         "Innovación", "Pensamiento de diseño", "Creatividad", "Emprendimiento"]
page("educacion.html", "Educación",
     "Talleres y cursos de tecnologías creativas en Chalco para jóvenes, escuelas e instituciones: diseño, fabricación digital y aprendizaje práctico.",
     hero_int("Aprende haciendo",
              "Un ecosistema donde generamos experiencias educativas prácticas sobre nuevas tecnologías creativas.",
              ["Educación"])
     + bloque("papel", f'''<div class="cabeza cabeza--sola cabeza--ancha"><h2>Talleres y cursos</h2>
  <p>Fórmate con nuestras actividades de educación. Si eres una persona curiosa, emprendedora o docente, o simplemente quieres aprender algo nuevo, aquí encuentras talleres y cursos prácticos en los que aprendes haciendo.</p></div>'''
              + '<ul class="temas" id="temas">' + "".join(f"<li>{escape(t)}</li>" for t in TEMAS)
              + '<li class="otro"><form id="form-tema" autocomplete="off"><label class="visually-hidden" for="tema-nuevo">Escribe otro tema que quieras aprender</label>'
                '<input id="tema-nuevo" type="text" maxlength="40" placeholder="¿Otro tema? Escríbelo y da Enter"><button type="submit" aria-label="Grabar tema">↵</button></form></li></ul>', "talleres")
     + bloque("hoja", f'''<div class="cabeza cabeza--sola cabeza--ancha"><h2>Instituciones</h2><div class="cabeza-txt"><p class="steam-p">Implementamos educación <span class="steam" tabindex="0" aria-label="STEAM: Ciencia, Tecnología, Ingeniería, Artes y Matemáticas"><b>STEAM</b><span class="def" role="tooltip"><i><b>S</b>Ciencia</i><i><b>T</b>Tecnología</i><i><b>E</b>Ingeniería</i><i><b>A</b>Artes</i><i><b>M</b>Matemáticas</i></span></span> llevando a escuelas, organizaciones, instituciones y comunidad en general, programas y productos con los que impartimos talleres y cursos para inspirar a niños, jóvenes y adultos a fabricar el futuro.</p></div></div>''' + filas([
         ("Programas educativos", "Contenidos prácticos adaptados a cada nivel y objetivo de aprendizaje."),
         ("Visitas de grupos y escuelas", "Recorridos y actividades en el taller para grupos escolares y comunitarios."),
         ("Proyectos con impacto", "Aprender resolviendo retos reales de la comunidad."),
         ("Consultoría", "Formación y consultoría para la escuela y el profesorado en el ámbito STEAM."),
         ("Aulas", "Puesta en marcha de espacios de innovación y educación basados en nuevas tecnologías."),
     ]), "instituciones")
     + llamado("Capacita a tu equipo o a tu grupo", "", "Solicitar información", cot("Educación / talleres")))

OG_POR_SLUG = {}


# ---- Comunidad ----
page("comunidad.html", "Comunidad",
     "Comunidad Fabjardin en Chalco: eventos, proyectos y noticias de las colaboraciones con instituciones, escuelas y emprendedores de la región.",
     hero_int("Crear es mejor en comunidad",
              "Eventos, proyectos y personas que se encuentran en Fabjardin para aprender, fabricar y colaborar.",
              ["Comunidad"])
     + bloque("papel", cabeza("Eventos y agenda", "Talleres, jornadas abiertas y encuentros con la comunidad.")
              + panel("Próximamente", "Escríbenos y te avisamos de las próximas actividades abiertas al público.", "Escríbenos", "contacto.html"), "agenda")
     + bloque("papel", cabeza("Noticias") + evidencias() + prensa(), "noticias"))

# Reseñas de Google Maps (capturas reales): (archivo, autor, estrellas, texto para accesibilidad)
RESENAS = [
    ("angeles", "Angeles Lucero Canales Hernández", 5,
     "¡Excelente servicio! Aprendí mucho más gracias a ustedes. Tienen buena atención a las necesidades y dudas que se tienen para nosotros como clientes o aprendices."),
    ("erik", "Erik Omar Alvarado Alcántara", 5,
     "Excelente atención, jóvenes preparados y capacitados. Muy recomendable si quieren desarrollar sus proyectos."),
    ("anuna", "Anuna", 5,
     "Me ayudaron a hacer un exhibidor de madera, en corte CNC como el que usan en sus eventos jeje. Ni idea de materiales pero me asesoraron super bien, corrigieron un diseño que me hicieron anteriormente en otro sitio. Buena atención del equipo, un poco lento pero entiendo que tienen mucha actividad. ¡Gracias!"),
    ("mercedes", "Mercedes Coronado", 5,
     "Muy buen trabajo con mucha calidad y sobre todo el ingeniero es un joven super talentoso"),
]


def resenas():
    cards = "".join(
        f'<figure class="res"><div class="res-est" role="img" aria-label="{n} de 5 estrellas">{"★" * n}</div>'
        f'<blockquote><p>{escape(t)}</p></blockquote><figcaption>{escape(a)}<span>Reseña en Google Maps</span></figcaption></figure>'
        for f, a, n, t in RESENAS)
    return (f'<section class="resenas" aria-label="Reseñas en Google Maps"><h2>Lo que dicen de nosotros</h2>'
            f'<div class="res-pista">{cards}</div>'
            f'<div class="res-pie"><a href="{CONTACT["maps"]}" target="_blank" rel="noopener">Ver todas en Google Maps</a></div></section>')


# ---- Contacto ----
opciones = "".join(f'<option value="{escape(o)}">{escape(o)}</option>' for o in SERVICE_OPTIONS)
c = CONTACT
page("contacto.html", "Contacto y cotización",
     "Cotiza tu proyecto de fabricación digital en Chalco: cuéntanos tu idea y recibe respuesta de Fabjardin por correo, teléfono o WhatsApp.",
     '<h1 class="visually-hidden">Contacto y cotización</h1>'
     + bloque("papel", f"""<div class="contacto-grid">
  <div class="formulario">
    <form id="form-cotizacion" novalidate>
      <div class="campos">
        <div class="campo"><label for="nombre">Nombre completo</label><input id="nombre" name="nombre" type="text" autocomplete="name" required></div>
        <div class="campo"><label for="email">Email de contacto</label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div class="campo"><label for="telefono">Teléfono (opcional)</label><input id="telefono" name="telefono" type="tel" autocomplete="tel"></div>
        <div class="campo"><label for="servicio">Servicio requerido</label><select id="servicio" name="servicio" required>{opciones}</select></div>
        <div class="campo ancho"><label for="descripcion">Descripción del proyecto</label><textarea id="descripcion" name="descripcion" required placeholder="Qué quieres fabricar, materiales, medidas, cantidad…"></textarea></div>
        <div class="trampa" aria-hidden="true"><label>No llenar<input name="_gotcha" type="text" tabindex="-1" autocomplete="off"></label></div>
      </div>
      <div class="fila-botones" style="margin-top:1.4rem"><button class="boton boton--lleno" type="submit">Enviar solicitud</button></div>
      <p class="aviso-form">{RAZON} usa tu nombre, correo, teléfono y la descripción de tu proyecto para responder tu solicitud y cotizar. Si no te opones, también para enviarte información de nuestros servicios y talleres; para oponerte escribe a {c['email']}. No incluyas datos sensibles (salud, creencias, etc.). Consulta el <a href="politica-de-privacidad.html">aviso de privacidad completo</a>.</p>
      <div id="form-estado" class="estado" role="status" aria-live="polite"></div>
    </form>
  </div>
  <div class="lado"><aside class="panel">
    <h3>Hablemos</h3>
    <p>También puedes escribirnos directamente. Respondemos a la brevedad.</p>
    <ul class="datos">
      <li><small>Correo</small><a href="mailto:{c['email']}">{c['email']}</a></li>
      <li><small>Teléfono</small><a href="tel:{c['tel_href']}">{c['tel_label']}</a></li>
      <li><small>WhatsApp</small><a id="btn-whatsapp" href="https://wa.me/525576571685" target="_blank" rel="noopener">Escríbenos por WhatsApp</a></li>
      <li><small>Ubicación</small><a href="{c['maps']}" target="_blank" rel="noopener">{escape(c['address'])}</a></li>
    </ul>
  </aside></div>
</div>""", "formulario")
     + bloque("hoja", resenas(), "resenas"))

# ---- Complementos de contenido (AEO/SEO): se insertan antes del llamado final ----
def faq_html(items):
    return '<div class="faq">' + "".join(f'<details class="faq-item"><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in items) + "</div>"


def insertar_antes(slug, marcador, html):
    t, d, c, n = PAGES[slug]
    i = c.rfind(marcador)
    PAGES[slug] = (t, d, (c[:i] + html + c[i:]) if i >= 0 else (c + html), n)


LLAMADO = '<section class="llamado">'
SERVICIOS_TXT = "corte y grabado láser CO2, grabado láser UV, impresión 3D en filamento y en resina, router CNC, corte de vinil, sublimación y estampado, letreros neón y electrónica, escaneo 3D, modelado 3D y CAD, mantenimiento de equipos y asesoría para innovar y emprender"

FAQ_INDEX = [
    ("¿Qué es Fabjardin?", "Fabjardin es un Fab Lab y centro de innovación y tecnologías creativas en Chalco, Estado de México. Fabricamos piezas y productos con tecnología digital, damos talleres y acompañamos a estudiantes, emprendedores y negocios."),
    ("¿Qué servicios ofrece Fabjardin?", "Ofrecemos " + SERVICIOS_TXT + "."),
    ("¿Dónde está Fabjardin?", f"Estamos en {DIR}. Atendemos a Chalco y a la Región Volcanes, y hacemos envíos."),
    ("¿Desde cuántas piezas trabajan?", "Desde una sola pieza hasta series. El precio depende del proyecto."),
    ("¿Cuánto tarda un pedido?", "Lo habitual es de 3 a 5 días, según la complejidad y la cantidad de piezas."),
    ("¿Qué archivos aceptan?", "Aceptamos cualquier archivo vectorial (SVG, DXF, AI, PDF). Si no tienes uno, también vectorizamos y diseñamos por ti."),
    ("¿Hacen envíos?", "Sí, hacemos envíos. Al cotizar dinos a dónde lo necesitas."),
]
FAQ_LAB = [
    ("¿Qué equipos tiene el laboratorio?", "Cortadoras y grabadoras láser CO2, grabadora láser UV, impresoras 3D de filamento y de resina, router CNC, plotter de corte de vinil, sublimación con plancha de calor y un área de electrónica. También contamos con un escáner 3D portátil Creality Pika para digitalizar objetos reales."),
    ("¿Necesito saber diseñar para fabricar una pieza?", "No. Si tienes una idea o un dibujo, modelamos en 3D y CAD o vectorizamos tu archivo, y te asesoramos con los materiales y el proceso."),
    ("¿Cómo pido una cotización?", "Cuéntanos qué necesitas en el formulario de contacto o por WhatsApp, y te respondemos con la mejor solución. Conviene adjuntar tu archivo o una referencia."),
    ("¿Cuánto tarda un trabajo?", "Lo habitual es de 3 a 5 días, según la complejidad y la cantidad. El precio depende del proyecto."),
    ("¿Hacen envíos?", "Sí. Fabricamos en Chalco y enviamos a donde lo necesites."),
]
FAQ_NOS = [
    ("¿Qué es un Fab Lab?", "Un Fab Lab (laboratorio de fabricación) es un espacio comunitario con herramientas de fabricación digital, como cortadoras láser, impresoras 3D y fresadoras CNC, donde las personas convierten ideas en objetos."),
    ("¿Fabjardin forma parte de la red mundial de Fab Labs?", "Sí. Fabjardin tiene perfil en la red Fab Lab, una comunidad internacional de laboratorios de fabricación digital nacida en el MIT."),
    ("¿Desde cuándo opera Fabjardin?", "Fabjardin opera desde marzo de 2019 en Chalco de Díaz Covarrubias, Estado de México."),
    ("¿A quién atiende Fabjardin?", "A estudiantes, personas con una idea, emprendedores, negocios, escuelas e instituciones de Chalco y la Región Volcanes."),
    ("¿Cómo puedo colaborar con Fabjardin?", "Colaboramos con escuelas, instituciones y gobierno en programas educativos y de innovación. Escríbenos y cuéntanos qué proyecto tienes en mente."),
]
FAQ_EDU = [
    ("¿Qué talleres imparte Fabjardin?", "Talleres prácticos de diseño 3D y CAD, corte y grabado láser, impresión 3D, electrónica creativa, vectorización y diseño gráfico, personalización textil, innovación, pensamiento de diseño, creatividad y emprendimiento."),
    ("¿Para quién son los talleres?", "Para estudiantes, docentes, emprendedores, empresas y cualquier persona curiosa que quiera aprender haciendo."),
    ("¿Los talleres tienen costo?", "Pueden tenerlo, y depende de lo que necesites. En programas sociales con colaboración, a veces no se cobra. Cuéntanos tu caso y lo definimos."),
    ("¿Trabajan con escuelas e instituciones?", "Sí. Colaboramos con escuelas, instituciones y gobierno: programas educativos, visitas de grupos, consultoría STEAM para el profesorado y puesta en marcha de aulas de innovación."),
    ("¿Puedo pedir un taller a la medida de mi grupo o empresa?", "Sí. Cuéntanos el objetivo, el nivel y el tamaño del grupo, y diseñamos la actividad contigo."),
    ("¿Dónde se imparten?", f"En nuestro laboratorio en {DIR}. Si tu institución necesita otra modalidad, lo platicamos."),
]
FAQ_ESC = [
    ("¿Qué escáner 3D usan?", "Un Creality Pika, escáner portátil de mano con láser azul y luz infrarroja. Declara una precisión de hasta 0.03 mm en condiciones de laboratorio; en la práctica depende del objeto y del entorno."),
    ("¿Qué tamaño de objeto pueden escanear?", "Desde unos 10 mm hasta unos 2 metros, según el fabricante. Cuéntanos las medidas y el material y confirmamos cómo capturarlo."),
    ("¿Escanean en mi domicilio o negocio?", "Sí. Escaneamos en nuestro laboratorio, trayéndonos la pieza, o en el lugar donde estés, porque el escáner es portátil. Cuéntanos dónde está el objeto y lo coordinamos."),
    ("¿Qué objetos puedo digitalizar?", "Piezas rotas o antiguas, artesanías, figuras, refacciones y partes del cuerpo para personalización médica."),
    ("¿Qué archivo recibo al final del escaneo?", "Un modelo 3D editable, que podemos entregarte en formatos como STL, OBJ o PLY, listo para modelar, modificar o fabricar."),
    ("¿Pueden fabricar una copia de la pieza escaneada?", "Sí. Con el archivo podemos imprimirla en 3D, cortarla con láser o tallarla en el router CNC, según el material y el uso."),
    ("¿Cuánto cuesta escanear una pieza?", "Depende del objeto y de lo que necesites obtener. Cuéntanos qué quieres digitalizar y te cotizamos."),
]
for _s, _f in (("index.html", FAQ_INDEX), ("laboratorio.html", FAQ_LAB), ("nosotros.html", FAQ_NOS), ("educacion.html", FAQ_EDU), ("escaner-3d-chalco.html", FAQ_ESC)):
    FAQ_POR_SLUG[_s] = _f

insertar_antes("index.html", "", bloque("papel", cabeza("Fabricación digital en Chalco")
    + '<div class="prosa"><p>Fabjardin es un Fab Lab y centro de innovación en Chalco, Estado de México. Aquí se junta lo que suele estar separado: las máquinas para fabricar, las personas que saben usarlas y un espacio para aprender. '
      'Puedes llegar con un archivo, con un dibujo en papel o solo con una idea, y salir con una pieza fabricada.</p>'
      f'<p>Trabajamos con {SERVICIOS_TXT}. Atendemos a Chalco y a la Región Volcanes, desde una pieza hasta series, y hacemos envíos.</p>'
      '<p>Además de fabricar, damos talleres, colaboramos con escuelas e instituciones, y acompañamos a quienes empiezan un proyecto o un negocio, desde la primera idea hasta el producto.</p></div>', "presentacion")
    + bloque("hoja", cabeza("Preguntas frecuentes") + faq_html(FAQ_INDEX), "preguntas"))
insertar_antes("laboratorio.html", LLAMADO, bloque("papel", cabeza("Preguntas frecuentes") + faq_html(FAQ_LAB), "preguntas"))
insertar_antes("nosotros.html", LLAMADO, bloque("papel", cabeza("Preguntas frecuentes") + faq_html(FAQ_NOS), "preguntas"))
insertar_antes("educacion.html", LLAMADO,
    bloque("papel", cabeza("Cómo trabajamos") + pasos([
        ("Cuéntanos tu objetivo", "Qué quieren aprender, a quién va dirigido y con qué nivel de experiencia."),
        ("Diseñamos la actividad", "Armamos un taller, programa o visita a la medida de tu grupo, escuela o empresa."),
        ("Aprendes haciendo", "Trabajamos con proyectos reales en el laboratorio, con herramientas de fabricación digital."),
        ("Damos seguimiento", "Te acompañamos para que lo aprendido se convierta en proyectos, y si hace falta, en emprendimiento."),
    ]), "proceso")
    + bloque("hoja", cabeza("Preguntas frecuentes") + faq_html(FAQ_EDU), "preguntas"))
insertar_antes("escaner-3d-chalco.html", '<section class="bloque bloque--papel" id="otros">',
    bloque("papel", cabeza("Para qué sirve escanear en 3D") + '<div class="prosa"><p>Escanear en 3D sirve cuando la pieza existe pero no tienes su plano. Capturamos la forma real del objeto y la convertimos en un archivo digital que se puede editar, medir, modificar y fabricar de nuevo.</p>'
      '<p>Es útil para reponer una pieza rota o descontinuada, para reproducir o mejorar una artesanía, para adaptar un accesorio a un objeto que ya tienes y para personalización médica a partir de partes del cuerpo. Después de escanear, el mismo laboratorio puede modelar ajustes en 3D y CAD y fabricar la pieza, así que no tienes que coordinar varios proveedores.</p>'
      '<p>Cada objeto es distinto: el tamaño, el material y el acabado influyen en cómo se captura. Por eso cotizamos según lo que quieras digitalizar. Cuéntanos qué necesitas y, si puedes, envíanos fotos y medidas.</p></div>', "para-que-sirve")
    + bloque("hoja", cabeza("Cómo trabajamos") + pasos([
        ("Cuéntanos qué quieres digitalizar", "Objeto, medidas, material y para qué necesitas el archivo. Puedes traernos la pieza o escaneamos en tu lugar."),
        ("Capturamos el objeto", "Lo escaneamos con un escáner portátil Creality Pika para obtener un modelo 3D fiel a la pieza real."),
        ("Preparamos el archivo", "Lo limpiamos y lo dejamos editable para modelar, modificar o fabricar."),
        ("Fabricamos si lo necesitas", "Con el archivo podemos imprimir en 3D, cortar con láser o tallar en router CNC."),
    ]), "proceso")
    + bloque("papel", cabeza("Preguntas frecuentes") + faq_html(FAQ_ESC), "preguntas"))

# ---- Legales ----
BORRADOR = '<div class="borrador">Borrador: este texto es una plantilla general y debe ser revisado y completado por la persona responsable, idealmente con asesoría legal, antes de la publicación definitiva.</div>'
FECHA_AVISO = "31 de diciembre de 2026"
page("politica-de-privacidad.html", "Aviso de privacidad", "Aviso de privacidad de Fabjardin.",
     hero_int("Aviso de privacidad", "Cómo tratamos tus datos personales.", ["Aviso de privacidad"])
     + bloque("papel", f"""<div class="prosa">
<p><strong>Última actualización:</strong> {FECHA_AVISO}. Este aviso se emite conforme a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP).</p>

<h2>1. Quién es el responsable de tus datos</h2>
<p>{RAZON} (en adelante, «Fabjardin»), con domicilio en C. 5 de Febrero No. 23, Col. La Bomba, C.P. 56600, Chalco de Díaz Covarrubias, Estado de México, es responsable del tratamiento de los datos personales que nos proporciones. Para cualquier asunto sobre tus datos puedes escribir a <a href="mailto:{c['email']}">{c['email']}</a> o llamar al <a href="tel:{c['tel_href']}">{c['tel_label']}</a>.</p>

<h2>2. Qué datos personales recabamos</h2>
<ul>
<li><strong>Datos de identificación y contacto:</strong> nombre, correo electrónico y teléfono (opcional).</li>
<li><strong>Datos del proyecto:</strong> el servicio que solicitas, la descripción de tu proyecto y los archivos o imágenes que decidas compartirnos.</li>
<li><strong>Datos de navegación:</strong> al visitar el sitio, el proveedor que lo aloja puede registrar tu dirección IP y datos técnicos del navegador. Fabjardin no los usa para identificarte.</li>
</ul>
<p>No solicitamos datos personales sensibles (como salud, origen étnico, creencias, vida sexual o datos biométricos). <strong>Por favor no los incluyas</strong> en el formulario ni en tus mensajes. Tampoco pedimos datos bancarios o financieros a través del sitio.</p>

<h2>3. Para qué usamos tus datos</h2>
<p><strong>Finalidades necesarias</strong> (sin ellas no podemos atenderte):</p>
<ul><li>Responder tus solicitudes y preparar tu cotización.</li><li>Dar seguimiento a tu proyecto, entrega y facturación, cuando aplique.</li><li>Inscribirte y contactarte sobre talleres o programas en los que participes.</li></ul>
<p><strong>Finalidades adicionales</strong> (puedes negarte y no afecta el servicio que solicitas):</p>
<ul><li>Enviarte información sobre nuestros servicios, talleres y actividades.</li></ul>
<p>Si no quieres que tratemos tus datos para las finalidades adicionales, escríbenos a <a href="mailto:{c['email']}">{c['email']}</a> con el asunto «No deseo comunicaciones». También puedes pedirlo en cualquier momento después.</p>

<h2>4. Menores de edad</h2>
<p>Algunas actividades educativas pueden incluir a personas menores de 18 años. En esos casos solo tratamos sus datos con el consentimiento de su madre, padre o tutor, y únicamente para la actividad en la que participan. Si crees que un menor nos envió datos sin ese consentimiento, escríbenos para eliminarlos.</p>

<h2>5. Con quién compartimos tus datos</h2>
<p>No vendemos ni cedemos tus datos a terceros para sus propios fines. Para operar usamos proveedores de servicios tecnológicos (para recibir el formulario, el correo electrónico y el alojamiento del sitio) que tratan datos por nuestra cuenta y solo para el servicio que nos prestan. Algunos pueden operar con servidores fuera de México.</p>
<p>Si nos escribes por WhatsApp, el servicio lo presta la propia aplicación, que trata tus datos conforme a sus políticas. El mapa de ubicación del sitio es un contenido de un tercero, que puede recibir tu dirección IP al cargarse.</p>
<p>No realizamos transferencias de datos que requieran tu consentimiento. Solo los comunicaríamos sin él en los casos que permite la ley, por ejemplo por mandato de una autoridad competente. Si en el futuro necesitáramos transferirlos con otra finalidad, te lo informaremos y te pediremos tu autorización antes.</p>

<h2>6. Cookies y tecnologías de rastreo</h2>
<p>Este sitio no usa cookies propias ni herramientas de analítica o publicidad que te rastreen. El mapa incrustado puede usar sus propias tecnologías según las políticas de su proveedor. Puedes bloquearlas desde la configuración de tu navegador.</p>

<h2>7. Tus derechos: acceso, rectificación, cancelación y oposición (ARCO)</h2>
<p>Tienes derecho a <strong>acceder</strong> a tus datos y conocer cómo los usamos, a <strong>rectificarlos</strong> si son inexactos, a <strong>cancelarlos</strong> y a <strong>oponerte</strong> a su tratamiento. También puedes <strong>revocar tu consentimiento</strong> en cualquier momento, sin efectos retroactivos, y <strong>limitar el uso o la divulgación</strong> de tus datos.</p>
<p><strong>Cómo ejercerlos:</strong> envía tu solicitud a <a href="mailto:{c['email']}">{c['email']}</a> con el asunto «Derechos ARCO», e incluye:</p>
<ul><li>tu nombre completo y un correo o medio para responderte;</li><li>una copia de una identificación oficial (o, si actúas por otra persona, el documento que acredite tu representación);</li><li>la descripción clara de los datos y del derecho que quieres ejercer;</li><li>cualquier dato que nos ayude a localizarlos.</li></ul>
<p>Te responderemos en un máximo de 20 días desde que recibamos tu solicitud. Si procede, la haremos efectiva dentro de los 15 días siguientes a nuestra respuesta. Ejercer estos derechos es gratuito; solo podrías cubrir, en su caso, los costos de reproducción o envío.</p>
<p>Si consideras que tu derecho no fue atendido, puedes acudir a la Secretaría Anticorrupción y Buen Gobierno, autoridad en materia de protección de datos personales en posesión de particulares.</p>

<h2>8. Cómo protegemos tus datos</h2>
<p>Usamos medidas razonables para proteger tus datos contra pérdida, acceso o uso no autorizado: el sitio se sirve con conexión cifrada (HTTPS) y el acceso a los mensajes recibidos está limitado al equipo de Fabjardin. Conservamos tus datos solo el tiempo necesario para las finalidades de este aviso y para cumplir obligaciones legales, y después los eliminamos o los dejamos de usar.</p>

<h2>9. Cambios a este aviso</h2>
<p>Si este aviso cambia, publicaremos la nueva versión en esta misma página con su fecha de actualización. Si el cambio altera las finalidades o las transferencias, te lo haremos saber por los medios de contacto que nos hayas dado.</p>

<h2>10. Tu consentimiento</h2>
<p>Al enviarnos tus datos por el formulario o por cualquier otro medio, después de haber tenido a tu disposición este aviso, entendemos que lo conoces y que aceptas el tratamiento que describe. Puedes retirar ese consentimiento cuando quieras, como se explica en el punto 7.</p></div>"""), noindex=True)
page("terminos-de-los-servicios.html", "Términos de los servicios", "Términos de los servicios de Fabjardin.",
     hero_int("Términos de los servicios", "Condiciones generales para el uso de nuestros servicios.", ["Términos de los servicios"])
     + bloque("papel", f"""<div class="prosa">{BORRADOR}
<h2>Cotizaciones</h2><p>Las cotizaciones se elaboran a partir de la información y los archivos que proporciones. Los precios y tiempos pueden cambiar si cambian las especificaciones del proyecto.</p>
<h2>Archivos y propiedad intelectual</h2><p>Al enviarnos archivos o diseños declaras tener derecho a usarlos. Los derechos sobre tus diseños siguen siendo tuyos.</p>
<h2>Uso de las instalaciones</h2><p>El uso del espacio y la maquinaria está sujeto a las reglas de seguridad y de operación que te indique el equipo de Fabjardin.</p>
<h2>Contacto</h2><p>Para cualquier duda escríbenos a <a href="mailto:{c['email']}">{c['email']}</a>.</p></div>"""), noindex=True)


# --------------------------------------------------------------------------
def write(path, contenido):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(contenido)


def main():
    for slug, (titulo, desc, cuerpo, noindex) in PAGES.items():
        write(slug, pagina(slug, titulo, desc, cuerpo, noindex))
    write("404.html", pagina(
        "404.html", "Página no encontrada", "La página que buscas no existe.",
        hero_int("No encontramos esa página", "Puede que el enlace haya cambiado.", ["Error 404"])
        + bloque("papel", '<div class="fila-botones"><a class="boton boton--lleno" href="index.html">Volver al inicio</a></div>'), noindex=True))
    write("formacion.html", f"""<!doctype html>
<html lang="es-MX"><head><meta charset="utf-8"><title>Educación · {NAME}</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE_URL}/educacion.html">
<meta http-equiv="refresh" content="0; url=educacion.html"></head>
<body><p>Esta página ahora es <a href="educacion.html">Educación</a>.</p>
<script>location.replace("educacion.html" + location.search + location.hash);</script></body></html>
""")
    for viejo, nombre in (("innovacion.html", "Innovación y emprendimiento"), ("emprendimiento.html", "Innovación y emprendimiento")):
        write(viejo, f"""<!doctype html>
<html lang="es-MX"><head><meta charset="utf-8"><title>{nombre} · {NAME}</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE_URL}/innovacion-y-emprendimiento.html">
<meta http-equiv="refresh" content="0; url=innovacion-y-emprendimiento.html"></head>
<body><p>Esta página ahora es <a href="innovacion-y-emprendimiento.html">{nombre}</a>.</p>
<script>location.replace("innovacion-y-emprendimiento.html" + location.search + location.hash);</script></body></html>
""")
    write("talleres-navidenos-chalco.html", f"""<!doctype html>
<html lang="es-MX"><head><meta charset="utf-8"><title>Comunidad · {NAME}</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE_URL}/comunidad.html">
<meta http-equiv="refresh" content="0; url=comunidad.html"></head>
<body><p>Este evento ya terminó. Mira <a href="comunidad.html">Comunidad</a>.</p>
<script>location.replace("comunidad.html" + location.search + location.hash);</script></body></html>
""")
    write("images/panal.svg", panal_svg())

    # llms.txt: guía en texto plano para asistentes de IA (formato llmstxt.org)
    L = [f"# {NAME}", "",
         "> Fab Lab y centro de innovación y tecnologías creativas en Chalco de Díaz Covarrubias, Estado de México. "
         "Fabricación digital (corte y grabado láser, impresión 3D, router CNC, corte de vinil, sublimación, electrónica), talleres, asesoría técnica, "
         "innovación y emprendimiento. Atiende a Chalco y la Región Volcanes, desde una pieza hasta series, con envíos. Tiempo habitual de entrega: 3 a 5 días; el precio depende del proyecto.", "",
         f"- Dirección: {DIR}", f"- Teléfono y WhatsApp: {CONTACT['tel_label']}", f"- Correo: {CONTACT['email']}", f"- Sitio: {SITE_URL}/", "",
         "## Servicios de fabricación"]
    for n, (sl, tit, desc, h1, intro, mats, usos) in SEO_SERV.items():
        L.append(f"- [{h1}]({SITE_URL}/{sl}): {desc}")
    L += ["", "## Organización",
          f"- [Laboratorio]({SITE_URL}/laboratorio.html): equipos y servicios de fabricación digital.",
          f"- [Innovación y emprendimiento]({SITE_URL}/{IE_SLUG}): acompañamiento de la idea al proyecto.",
          f"- [Educación]({SITE_URL}/educacion.html): talleres, programas para escuelas e instituciones.",
          f"- [Comunidad]({SITE_URL}/comunidad.html): noticias, menciones en prensa y próximas actividades.",
          f"- [Nosotros]({SITE_URL}/nosotros.html): misión, visión, impacto y red mundial de Fab Labs.",
          f"- [Contacto y cotización]({SITE_URL}/contacto.html): formulario, teléfono, WhatsApp y ubicación.", "",
          "## Zonas que atendemos"]
    for z in ZONAS:
        L.append(f"- [{z['nombre']}]({SITE_URL}/{z['slug']}): {z['desc']}")
    L += ["", "## Opcional", f"- [Aviso de privacidad]({SITE_URL}/politica-de-privacidad.html)", f"- [Sitemap XML]({SITE_URL}/sitemap.xml)", ""]
    write("llms.txt", "\n".join(L))

    write("images/panal-claro.svg", panal_svg("#ffffff", ".08"))

    urls = [s for s, p in PAGES.items() if not p[3]]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    import subprocess as _sp
    def _lastmod(f):
        try:
            ruta = os.path.join(ROOT, f)
            if _sp.run(["git", "diff", "--quiet", "HEAD", "--", ruta], cwd=ROOT).returncode != 0:
                return _time.strftime("%Y-%m-%d")
            r = _sp.run(["git", "log", "-1", "--format=%cs", "--", ruta], cwd=ROOT, capture_output=True, text=True).stdout.strip()
            return r or _time.strftime("%Y-%m-%d")
        except Exception:
            return _time.strftime("%Y-%m-%d")
    for s in urls:
        sm.append(f"  <url><loc>{SITE_URL}/{'' if s == 'index.html' else s}</loc><lastmod>{_lastmod(s)}</lastmod></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    write(".nojekyll", "")
    print(f"OK: {len(PAGES) + 1} páginas generadas")


if __name__ == "__main__":
    main()
