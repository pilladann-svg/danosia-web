# -*- coding: utf-8 -*-
"""Genera la web de ventas de danosia.app en ./site a partir de datos.py.

Uso:  python -I build.py

No toca las páginas que Meta exige (/privacidad/, /terminos/, /eliminacion-de-datos/),
ni /conectar/, ni styles.css, fonts/ y favicon.svg.
"""
import datetime
import hashlib
import html
import json
import os
import sys
from urllib.parse import quote

from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import datos  # noqa: E402
import iconos  # noqa: E402

SITE = os.path.join(AQUI, 'site')
ASSETS = os.path.join(AQUI, 'assets')
FUENTES_IMG = os.path.join(AQUI, 'fuentes-img')
FUENTE = os.path.join(SITE, 'fonts', 'archivo-latin.woff2')
with open(os.path.join(ASSETS, 'web.css'), 'rb') as _f:
    CSS_V = hashlib.sha256(_f.read()).hexdigest()[:8]
DOMINIO = datos.DOMINIO
ANIO = datetime.date.today().year

e = html.escape


# ---------------------------------------------------------------- utilidades
def wa_link(texto=datos.WA_TEXTO):
    """Enlace a WhatsApp del número DANOS con un texto genérico (sin datos personales)."""
    return f'https://wa.me/{datos.WA_NUMERO}?text=' + quote(texto)


def ld(obj):
    return ('<script type="application/ld+json">'
            + json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
            + '</script>')


def migas_ld(migas):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
            'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': DOMINIO + u}
                                for i, (n, u) in enumerate(migas)]}


def menu_html():
    rubros = ''.join(f'<li><a href="{r["ruta"]}">{e(r["nombre"])}</a></li>' for r in datos.RUBROS)
    return (
        '<ul class="m" id="menu">'
        '<li><a href="/#lo-que-recibes">El asistente</a></li>'
        '<li><a href="/#casos">Casos</a></li>'
        '<li><a href="/#como-trabajamos">Cómo trabajamos</a></li>'
        f'<li class="desp"><details><summary>Rubros</summary><ul>{rubros}</ul></details></li>'
        '<li><a href="/#preguntas">Preguntas</a></li>'
        '</ul>')


def pie():
    n = datos.NEGOCIO
    rubros = ''.join(f'<li><a href="{r["ruta"]}">{e(r["nombre"])}</a></li>' for r in datos.RUBROS)
    return f"""<footer class="pie"><div class="wrap pie-g">
<div><a class="logo" href="/">Danos <b>IA</b></a>
<p>Asistentes de WhatsApp con inteligencia artificial para negocios de {n['ciudad']}, {n['pais']}.</p>
<p><a href="mailto:{n['correo']}">{n['correo']}</a><br><a href="{e(wa_link())}" rel="noopener">WhatsApp {n['tel_txt']}</a><br><a href="{n['instagram']}" rel="noopener">Instagram @danos_ia</a></p></div>
<div><p class="pie-t">Rubros</p><ul>{rubros}</ul></div>
<div><p class="pie-t">Legal</p><ul><li><a href="/privacidad/">Privacidad</a></li><li><a href="/terminos/">Términos</a></li><li><a href="/eliminacion-de-datos/">Eliminación de datos</a></li></ul></div>
</div><p class="wrap copy">© {ANIO} Danos IA · {n['ciudad']}, {n['pais']}</p></footer>"""


def widget():
    w = datos.WIDGET
    attrs = ' '.join(f'{k}="{e(v)}"' for k, v in w.items() if k != 'src')
    return f'<script src="{w["src"]}" defer {attrs}></script>'


SCRIPT = """<script>(function(){var d=document.documentElement;d.className=d.className.replace('no-js','js');
var b=document.querySelector('.menu-btn'),m=document.getElementById('menu');
if(b&&m){b.addEventListener('click',function(){var a=m.classList.toggle('abierto');b.setAttribute('aria-expanded',a?'true':'false');});
m.addEventListener('click',function(ev){if(ev.target.closest('a')){m.classList.remove('abierto');b.setAttribute('aria-expanded','false');}});}
document.addEventListener('click',function(ev){document.querySelectorAll('nav details[open]').forEach(function(x){if(!x.contains(ev.target))x.removeAttribute('open');});});
document.querySelectorAll('[data-abrir-danna]').forEach(function(a){a.addEventListener('click',function(ev){
var f=document.getElementById('cbw-fab');if(!f)return;ev.preventDefault();
var p=document.getElementById('cbw-panel');if(!(p&&p.classList.contains('open')))f.click();});});
})();</script>"""


def pagina(ruta, title, description, cuerpo, *, schemas=(), migas=None,
           robots='index, follow, max-image-preview:large', precarga=''):
    assert 50 <= len(title) <= 60, (ruta, len(title), title)
    assert 145 <= len(description) <= 160, (ruta, len(description), description)
    todos = list(schemas) + ([migas_ld(migas)] if migas else [])
    miga_html = ''
    if migas:
        partes = [f'<a href="{u}">{e(n)}</a>' for n, u in migas[:-1]] + [f'<span aria-current="page">{e(migas[-1][0])}</span>']
        miga_html = '<nav class="migas" aria-label="Migas de pan">' + ' <span aria-hidden="true">›</span> '.join(partes) + '</nav>'
    return f"""<!doctype html>
<html lang="es-EC" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{DOMINIO}{ruta}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_EC">
<meta property="og:site_name" content="Danos IA">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{DOMINIO}{ruta}">
<meta property="og:image" content="{DOMINIO}/img/og-danosia.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e0d0c">
<meta name="color-scheme" content="dark">
<link rel="preload" href="/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
{precarga}<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/css/web.css?v={CSS_V}">
{''.join(ld(s) for s in todos)}
</head>
<body>
<a class="saltar" href="#contenido">Ir al contenido</a>
<header class="top"><nav class="cap" aria-label="Menú principal">
<a class="logo" href="/" aria-label="Danos IA, inicio">Danos <b>IA</b></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">Menú</button>
{menu_html()}
<a class="pill cap-cta" href="{e(wa_link())}" rel="noopener">Agenda tu demostración</a>
</nav></header>
<main id="contenido">
{miga_html}
{cuerpo}
</main>
{pie()}
<a class="wa-flot" href="{e(wa_link())}" rel="noopener" aria-label="Escríbenos por WhatsApp">{iconos.WHATSAPP}</a>
{SCRIPT}
{widget()}
</body>
</html>
"""


def escribir(ruta, contenido):
    """Escribe site/<ruta>/index.html (si ruta termina en /) o el archivo site/<ruta>."""
    rel = ruta.strip('/')
    destino = os.path.join(SITE, rel, 'index.html') if ruta.endswith('/') else os.path.join(SITE, rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, 'w', encoding='utf-8', newline='\n') as f:
        f.write(contenido)


# ---------------------------------------------------------------- piezas comunes
def faq_ld(pares):
    return {'@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': p,
                            'acceptedAnswer': {'@type': 'Answer', 'text': r}} for p, r in pares]}


def faq_html(pares):
    return ''.join(f'<details><summary>{e(p)}</summary><p>{e(r)}</p></details>' for p, r in pares)


def negocio_ld():
    n = datos.NEGOCIO
    return {'@context': 'https://schema.org', '@type': 'ProfessionalService', '@id': DOMINIO + '/#negocio',
            'name': n['nombre'], 'url': DOMINIO + '/', 'email': n['correo'], 'telephone': n['telefono'],
            'image': DOMINIO + '/img/og-danosia.jpg',
            'description': ('Asistentes de WhatsApp con inteligencia artificial y panel de clientes para negocios '
                            'pequeños y medianos de Quito: atención al instante, citas y seguimientos.'),
            'areaServed': {'@type': 'City', 'name': 'Quito'},
            'address': {'@type': 'PostalAddress', 'addressLocality': 'Quito', 'addressRegion': 'Pichincha',
                        'addressCountry': 'EC'},
            'knowsLanguage': 'es', 'sameAs': [n['instagram']]}


def servicio_ld(nombre='Asistente de WhatsApp con IA y panel de clientes', publico=None):
    s = {'@context': 'https://schema.org', '@type': 'Service', 'name': nombre,
         'serviceType': 'Automatización de la atención por WhatsApp con inteligencia artificial',
         'provider': {'@id': DOMINIO + '/#negocio'}, 'areaServed': {'@type': 'City', 'name': 'Quito'},
         'description': ('Asistente que contesta WhatsApp, Instagram, Messenger y el chat de la web al instante, '
                         'propone citas del calendario y avisa al dueño en el celular para que apruebe.')}
    if publico:
        s['audience'] = {'@type': 'BusinessAudience', 'name': publico}
    return s


def canales():
    return ('<div class="ics" role="group" aria-label="Canales que atiende el asistente">'
            f'<span class="ic ic-wa" role="img" aria-label="WhatsApp">{iconos.WHATSAPP}</span>'
            f'<span class="ic ic-ig" role="img" aria-label="Instagram">{iconos.INSTAGRAM}</span>'
            f'<span class="ic ic-ms" role="img" aria-label="Messenger">{iconos.MESSENGER}</span>'
            f'<span class="ic ic-web" role="img" aria-label="Chat de tu web">{iconos.CHAT}</span></div>')


def tarjeta_caso(c, boton=False):
    extra = (f'<p class="mas"><a href="{e(wa_link())}" data-abrir-danna rel="noopener">Habla con Danna</a></p>'
             if boton else '')
    return (f'<article class="case"><div class="top"><span>{e(c["tipo"])}</span>'
            f'<span class="badge">{e(c["cifra"])}</span></div><h3>{e(c["titulo"])}</h3>'
            f'<p class="w">{e(c["donde"])}</p><p>{e(c["texto"])}</p>{extra}</article>')


def franja_cta(texto_wa=datos.WA_TEXTO, titulo='¿Qué tarea te gustaría dejar de hacer?',
               sub='Agenda tu demostración sin costo: te mostramos el asistente con ejemplos de tu propio negocio.'):
    return (f'<section class="cta" id="contacto"><div><h2>{e(titulo)}</h2><p>{e(sub)}</p></div>'
            f'<a class="pill oscuro" href="{e(wa_link(texto_wa))}" rel="noopener">Agenda tu demostración</a></section>')


# ---------------------------------------------------------------- portada
def portada():
    casos = ''.join(tarjeta_caso(c, boton=c['titulo'].startswith('Danna')) for c in datos.CASOS)
    rubros = ''.join(f'<li><a href="{r["ruta"]}"><b>{e(r["corto"])}</b><span>{e(r["nombre"])}</span></a></li>'
                     for r in datos.RUBROS)
    filas = [('Chats', 'Si estás atendiendo, nadie responde.', 'Tu asistente contesta al instante, de día y de noche.'),
             ('Citas', 'Ida y vuelta de mensajes para cuadrar una hora.',
              'Propone horarios libres de tu calendario; tú apruebas con un toque.'),
             ('Seguimiento', 'Se te olvida volver a escribirle al cliente.', 'Recordatorios y seguimientos que salen solos.'),
             ('Clientes', 'Datos sueltos entre chats, cuadernos y la memoria.',
              'Cada cliente con su historial y sus citas en tu panel.')]
    tabla = ''.join(f'<tr><th scope="row">{a}</th><td class="no" data-l="Hoy">{b}</td>'
                    f'<td class="si" data-l="Con DANOS IA">{c}</td></tr>' for a, b, c in filas)
    testimonios = ''
    if datos.TESTIMONIOS_REALES:
        t = ''.join(f'<figure class="case"><blockquote>"{e(x["texto"])}"</blockquote>'
                    f'<figcaption>{e(x["quien"])} · {e(x["negocio"])}</figcaption></figure>'
                    for x in datos.TESTIMONIOS_REALES)
        testimonios = (f'<section id="testimonios" class="wrap sec"><p class="eyb">Testimonios</p>'
                       f'<h2>Lo que dicen quienes ya lo usan</h2><div class="g2">{t}</div></section>')
    cuerpo = f"""
<div class="grain"><div class="wrap hero">
<div class="hero-tx">
<p class="chip"><i aria-hidden="true"></i> Asistente de IA · API oficial de WhatsApp · Quito</p>
<h1>Un asistente que contesta tu <span class="grad">WhatsApp</span> y agenda tus citas</h1>
<p class="lead">Responde al instante con la información de tu negocio, propone citas de tu calendario y te avisa en el celular. Tú apruebas con un toque. Lo instalamos en tu mismo número y lo cuidamos cada mes.</p>
<div class="btns"><a class="pill" href="{e(wa_link())}" rel="noopener">Agenda tu demostración sin costo</a>
<a class="ghost" href="{e(wa_link('Hola Danna, quiero saber cómo funciona el asistente'))}" data-abrir-danna rel="noopener">Habla con Danna</a></div>
<p class="tiny">45 minutos, en persona en Quito o por videollamada: te lo mostramos funcionando y vemos qué más se puede automatizar en tu negocio.</p>
<p class="confianza"><span class="c-wa">{iconos.WHATSAPP}</span><span>API oficial de WhatsApp Business</span><span class="sep" aria-hidden="true"></span><span>Proveedor de tecnología aprobado por Meta <b class="ok" aria-hidden="true">✓</b></span></p>
</div>
<div class="stage" aria-hidden="true">
{canales()}
<div class="screen">
<div class="bar"><span>Tu panel · Bandeja</span><span class="vivo">● En línea</span></div>
<div class="cols">
<div class="col"><p class="h6">Nuevos</p><p class="lead-c"><i class="av">CM</i>Carla M.<span class="tag">WhatsApp</span></p><p class="lead-c"><i class="av">JP</i>Jorge P.<span class="tag">Web</span></p><p class="lead-c"><i class="av">AL</i>Ana L.<span class="tag">IG</span></p></div>
<div class="col"><p class="h6">Cita propuesta</p><p class="lead-c"><i class="av">RV</i>Rosa V.<span class="tag">jue 10:00</span></p><p class="lead-c"><i class="av">DS</i>Diego S.<span class="tag">vie 15:30</span></p></div>
<div class="col"><p class="h6">Confirmada</p><p class="lead-c"><i class="av">MT</i>Marta T.<span class="tag">✓</span></p><p class="lead-c"><i class="av">LQ</i>Luis Q.<span class="tag">✓</span></p></div>
</div></div>
<div class="float f1"><p class="f-t">✓ Hoy en tu negocio <span class="ej">Ejemplo</span></p><p class="f-s">respondido por tu asistente</p>
<div class="k"><div><b>23</b><span>chats</span></div><div><b>5</b><span>citas</span></div><div><b>0</b><span>sin respuesta</span></div></div></div>
<div class="float f2"><p class="who">Nueva cita · Danna</p><p>"Listo, te agendé el jueves a las 10:00. Te confirmo un día antes."</p></div>
</div>
</div></div>

<section id="problema" class="wrap sec">
<p class="eyb">El problema</p>
<h2>¿Cuánto tiempo se te va en el WhatsApp?</h2>
<p class="sub">Lo mismo de siempre, todos los días. Así cambia con un asistente y tu panel.</p>
<table class="cmp"><thead><tr><td></td><th scope="col">Hoy</th><th scope="col" class="si">Con DANOS IA</th></tr></thead>
<tbody>{tabla}</tbody></table>
</section>

<span id="servicios" class="ancla"></span>
<section id="lo-que-recibes" class="wrap sec">
<p class="eyb">Lo que recibes</p>
<h2>Tu asistente y tu panel, listos para usar</h2>
<p class="sub">Lo instalamos con la información de tu negocio, en tu mismo número, y te enseñamos a usarlo.</p>
<div class="g2">
<article class="feat"><div class="art" aria-hidden="true"><div class="ui"><p class="bub">Hola, ¿atienden el sábado?</p><p class="bub me">¡Hola! Sí, el sábado de 9:00 a 13:00. ¿Te agendo una cita?</p></div></div>
<div class="tx"><span class="lbl">💬 El asistente</span><h3>Contesta al instante, en todos tus canales</h3><p>WhatsApp, Instagram, Messenger y el chat de tu web, con tus precios, horarios y forma de hablar. Si algo es delicado, te lo pasa a ti.</p></div></article>
<article class="feat"><div class="art" aria-hidden="true"><div class="ui"><p class="r"><b>Cita propuesta</b><span>jue 10:00</span></p><p class="r"><span>Rosa V. · Limpieza</span><span class="acc">Confirmar · No disponible</span></p></div></div>
<div class="tx"><span class="lbl">📅 La agenda</span><h3>Propone citas de tu calendario</h3><p>Mira tu Google Calendar, ofrece horarios libres y recuerda la cita al cliente. Tú decides si la confirmas.</p></div></article>
<article class="feat"><div class="art" aria-hidden="true"><div class="ui"><p class="r"><b>Nueva solicitud de cita</b><span>ahora</span></p><p class="r"><span>Rosa V. · jue 10:00</span></p><p class="r"><span class="acc">Confirmar</span><b>No disponible</b></p></div></div>
<div class="tx"><span class="lbl">📱 Los avisos</span><h3>Te avisa en el celular</h3><p>Cada cita, cambio o cliente que pide hablar contigo te llega como aviso, con botones para responder sin abrir nada.</p></div></article>
<article class="feat"><div class="art" aria-hidden="true"><div class="ui"><p class="r"><b>Bandeja</b><span>3 sin leer</span></p><p class="r"><span>Clientes</span><b>148</b></p><p class="r"><span>Citas de la semana</span><b>12</b></p></div></div>
<div class="tx"><span class="lbl">🗂️ El panel</span><h3>Todo en un solo lugar</h3><p>Todas las conversaciones, cada cliente con su historial y la agenda, en la computadora o en el celular. Puedes entrar y responder tú cuando quieras.</p></div></article>
</div>
</section>

<section id="a-medida" class="wrap sec">
<p class="eyb">Además, a medida</p>
<h2>¿Te quita tiempo otra tarea?</h2>
<p class="sub">Si en el diagnóstico vemos algo más que se repite, también lo automatizamos.</p>
<div class="steps">
<article class="step"><span class="lbl">🔁 Procesos</span><h3>Procesos que se hacen solos</h3><p>Reportes, listas de cobranza, recordatorios e informes que se arman cada día sin copiar y pegar.</p></article>
<article class="step"><span class="lbl">📲 Apps</span><h3>Apps sencillas</h3><p>Para registrar ventas, servicios y seguimientos desde el celular, con tus propias hojas.</p></article>
<article class="step"><span class="lbl">📣 Anuncios</span><h3>Anuncios con IA</h3><p>Imágenes, videos y textos para tus redes, listos para publicar. Tú solo los apruebas.</p></article>
</div>
</section>

<section id="casos" class="wrap sec">
<p class="eyb">Casos reales</p>
<h2>Sistemas que hoy usan negocios de verdad</h2>
<p class="sub">Sin nombres, por la privacidad de nuestros clientes.</p>
<div class="g2">{casos}</div>
</section>

<section id="como-trabajamos" class="wrap sec">
<p class="eyb">Cómo trabajamos</p>
<h2>Primero entendemos tu negocio</h2>
<p class="sub">No vendemos un programa: miramos qué te quita tiempo y empezamos por ahí.</p>
<ol class="steps">
<li class="step"><span class="num">01</span><h3>Demostración y diagnóstico</h3><p>45 minutos sin costo: te mostramos el asistente funcionando y vemos qué tareas se repiten en tu negocio.</p></li>
<li class="step"><span class="num">02</span><h3>Piloto</h3><p>Lo instalamos con tus datos y tu número, lo probamos contigo y ajustamos antes de encenderlo.</p></li>
<li class="step"><span class="num">03</span><h3>Acompañamiento</h3><p>Lo cuidamos cada mes, medimos resultados y agregamos lo siguiente cuando estés listo.</p></li>
</ol>
</section>

<section id="distintos" class="wrap sec">
<p class="eyb">Por qué DANOS IA</p>
<h2>En qué somos distintos</h2>
<div class="g4">
<div class="why"><span class="ico" aria-hidden="true">✓</span><div><h3>La IA propone, tú decides</h3><p>Nada importante sale sin tu aprobación: citas, precios especiales o respuestas delicadas.</p></div></div>
<div class="why"><span class="ico ico-wa" aria-hidden="true">{iconos.WHATSAPP}</span><div><h3>Tu mismo número de WhatsApp</h3><p>Funciona en tu número de siempre: sigues usando WhatsApp Business en tu celular como hasta hoy.</p></div></div>
<div class="why"><span class="ico" aria-hidden="true">⌂</span><div><h3>En persona, en Quito</h3><p>Te visitamos, lo instalamos contigo y te enseñamos a usarlo.</p></div></div>
<div class="why"><span class="ico" aria-hidden="true">◎</span><div><h3>Todo en un solo lugar</h3><p>Chats, citas, clientes y avisos en tu panel, también desde el celular.</p></div></div>
</div>
</section>

<section id="rubros" class="wrap sec">
<p class="eyb">Para tu negocio</p>
<h2>Mira cómo funciona en tu rubro</h2>
<ul class="rubros">{rubros}</ul>
</section>

<section id="preguntas" class="wrap sec faq">
<p class="eyb">Preguntas frecuentes</p>
<h2>Lo que nos preguntan antes de empezar</h2>
{faq_html(datos.FAQ_PORTADA)}
</section>
{testimonios}
<div class="wrap">{franja_cta()}</div>
"""
    return pagina('/', datos.PORTADA['title'], datos.PORTADA['description'], cuerpo,
                  schemas=[negocio_ld(), servicio_ld(), faq_ld(datos.FAQ_PORTADA)])


# ---------------------------------------------------------------- rubros
def pagina_rubro(r):
    casos = {c['titulo']: c for c in datos.CASOS}
    tarjetas = ''.join(tarjeta_caso(casos[t], boton=t.startswith('Danna'))
                       for t in (r['caso'], r.get('caso2')) if t)
    tareas = ''.join(f'<li>{e(t)}</li>' for t in r['tareas'])
    chat = ''.join(f'<p class="bub{" me" if q == "asistente" else ""}"><span class="sr">'
                   f'{"Asistente" if q == "asistente" else "Cliente"}: </span>{e(t)}</p>'
                   for q, t in r['conversacion'])
    otros = ' · '.join(f'<a href="{x["ruta"]}">{e(x["corto"])}</a>' for x in datos.RUBROS if x is not r)
    corto = r['corto'].lower()
    cuerpo = f"""
<div class="grain"><div class="wrap hero hero-rubro">
<div class="hero-tx">
<p class="chip"><i aria-hidden="true"></i> Asistente de IA · {e(r['nombre'])} · Quito</p>
<h1>{e(r['h1'])}</h1>
<p class="lead">{e(r['intro'])}</p>
<div class="btns"><a class="pill" href="{e(wa_link(r['wa_texto']))}" rel="noopener">Agenda tu demostración sin costo</a>
<a class="ghost" href="{e(wa_link('Hola Danna, quiero saber cómo funciona el asistente para ' + r['singular']))}" data-abrir-danna rel="noopener">Habla con Danna</a></div>
<p class="confianza"><span class="c-wa">{iconos.WHATSAPP}</span><span>API oficial de WhatsApp Business</span><span class="sep" aria-hidden="true"></span><span>Proveedor de tecnología aprobado por Meta <b class="ok" aria-hidden="true">✓</b></span></p>
</div>
<div class="chat-cel">{canales()}<div class="cel" role="group" aria-label="Conversación de ejemplo">{chat}</div></div>
</div></div>

<section class="wrap sec">
<p class="eyb">{e(r['nombre'])}</p>
<h2>¿Qué tareas se pueden automatizar en {e(r['singular'])}?</h2>
<p class="sub">Estas son las que más tiempo quitan cada día y que el asistente hace por ti:</p>
<ul class="lista">{tareas}</ul>
<p>Además recibes la agenda conectada a tu calendario, los avisos en el celular y tu panel con todos los clientes. <a href="/#lo-que-recibes">Mira todo lo que recibes</a>.</p>
</section>

<section class="wrap sec dos">
<div><p class="eyb">Así funciona</p><h2>{e(r['h2_conversacion'])}</h2><p>{e(r['texto_conversacion'])}</p>
</div>
<ol class="pasos"><li><b>El cliente escribe</b> por WhatsApp, Instagram o tu web, a cualquier hora.</li>
<li><b>El asistente responde</b> con tu información y propone el siguiente paso.</li>
<li><b>Te llega un aviso</b> al celular con los botones para aprobar.</li>
<li><b>Tú decides</b> y el cliente recibe la respuesta al momento.</li></ol>
</section>

<section class="wrap sec">
<p class="eyb">Caso real</p>
<h2>¿Hay un caso real parecido?</h2>
<p class="sub">Sí. Sin nombres, por la privacidad de nuestros clientes.</p>
<div class="g2">{tarjetas}</div>
</section>

<section class="wrap sec faq">
<p class="eyb">Preguntas frecuentes</p>
<h2>Lo que preguntan sobre el asistente para {e(corto)}</h2>
{faq_html(r['faq'])}
<p class="otros">Otros rubros: {otros}</p>
</section>
<div class="wrap">{franja_cta(r['wa_texto'], '¿Lo vemos funcionando en tu negocio?',
                               f"Agenda tu demostración sin costo: en 45 minutos te mostramos el asistente con ejemplos de {r['singular']} como el tuyo.")}</div>
"""
    return pagina(r['ruta'], r['title'], r['description'], cuerpo,
                  schemas=[servicio_ld(f"Asistente de WhatsApp con IA para {corto}", r['nombre']), faq_ld(r['faq'])],
                  migas=[('Inicio', '/'), (r['nombre'], r['ruta'])])


# ---------------------------------------------------------------- buscadores y 404
BOTS_IA = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'PerplexityBot',
           'Google-Extended']


def robots_txt():
    bots = ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in BOTS_IA)
    return f'User-agent: *\nAllow: /\nDisallow: /conectar/\n\n{bots}Sitemap: {DOMINIO}/sitemap.xml\n'


def rutas_sitemap():
    return ['/', *[r['ruta'] for r in datos.RUBROS], '/privacidad/', '/terminos/', '/eliminacion-de-datos/']


def sitemap_xml():
    hoy = datetime.date.today().isoformat()
    urls = ''.join(f'<url><loc>{DOMINIO}{u}</loc><lastmod>{hoy}</lastmod></url>' for u in rutas_sitemap())
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')


def llms_txt():
    n = datos.NEGOCIO
    rubros = ''.join(f'- [{r["nombre"]}]({DOMINIO}{r["ruta"]}): {r["intro"].split(":")[0]}.\n' for r in datos.RUBROS)
    faq = ''.join(f'- {p} {r}\n' for p, r in datos.FAQ_PORTADA)
    casos = ''.join(f'- {c["titulo"]} ({c["donde"]}): {c["texto"]} Dato: {c["cifra"]}.\n' for c in datos.CASOS)
    return (f"# Danos IA\n\n> Danos IA instala en negocios pequeños y medianos de {n['ciudad']}, {n['pais']}, un asistente "
            "de WhatsApp con inteligencia artificial y su panel de clientes: contesta al instante, propone citas del "
            "calendario y avisa al dueño en el celular para que apruebe. Funciona en el mismo número del negocio, con la "
            "API oficial de WhatsApp Business. La puerta de entrada es una demostración y diagnóstico sin costo de 45 "
            "minutos, en persona en Quito o por videollamada. No publica precios: se cotiza tras el diagnóstico.\n\n"
            f"## Contacto\n\n- WhatsApp: {n['telefono']} ({wa_link()})\n- Correo: {n['correo']}\n"
            f"- Instagram: {n['instagram']}\n- Web: {DOMINIO}/\n\n"
            f"## Páginas por rubro\n\n{rubros}\n## Casos reales (sin nombres)\n\n{casos}\n"
            f"## Preguntas frecuentes\n\n{faq}")


def pagina_404():
    cuerpo = f"""
<div class="grain"><div class="wrap hero hero-404"><div class="hero-tx">
<p class="chip"><i aria-hidden="true"></i> Error 404</p>
<h1>Esta página no existe o cambió de lugar</h1>
<p class="lead">Puede que el enlace esté mal escrito o que la página ya no exista. Desde aquí puedes volver al inicio, ver cómo funciona el asistente en tu rubro o escribirnos.</p>
<div class="btns"><a class="pill" href="/">Volver al inicio</a>
<a class="ghost" href="{e(wa_link())}" rel="noopener">Agenda tu demostración</a></div>
<ul class="rubros">{''.join(f'<li><a href="{r["ruta"]}"><b>{e(r["corto"])}</b><span>{e(r["nombre"])}</span></a></li>' for r in datos.RUBROS)}</ul>
</div></div></div>
"""
    return pagina('/404.html', 'Esta página no existe o cambió de lugar | Danos IA',
                  'La página que buscas no está en danosia.app. Vuelve al inicio, mira el asistente de WhatsApp con IA '
                  'para tu rubro o agenda tu demostración sin costo.',
                  cuerpo, robots='noindex, follow')


# ---------------------------------------------------------------- imágenes
def webp(origen, destino_rel, ancho, alto=None, calidad=74):
    """Convierte a WebP (o JPEG si destino termina en .jpg). Con alto, recorta al centro a esa proporción."""
    with Image.open(origen) as im0:
        im = im0.convert('RGB')
    if alto:
        prop = ancho / alto
        w, h = im.size
        if w / h > prop:
            nw = int(h * prop); x = (w - nw) // 2; im = im.crop((x, 0, x + nw, h))
        else:
            nh = int(w / prop); y = (h - nh) // 3; im = im.crop((0, y, w, y + nh))
        im = im.resize((ancho, alto), Image.LANCZOS)
    else:
        im.thumbnail((ancho, ancho * 4), Image.LANCZOS)
    destino = os.path.join(SITE, destino_rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    if destino.endswith('.jpg'):
        im.save(destino, 'JPEG', quality=82, optimize=True, progressive=True)
    else:
        im.save(destino, 'WEBP', quality=calidad, method=6)
    return im.size


def _fuente(tam, peso):
    f = ImageFont.truetype(FUENTE, tam)
    f.set_variation_by_axes([peso])
    return f


def crear_og(destino):
    """Imagen para compartir (1200x630): fondo oscuro, marca y la frase del H1."""
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), '#0e0d0c')
    brillo = Image.new('RGB', (W, H), '#0e0d0c')
    ImageDraw.Draw(brillo).ellipse((620, -260, 1420, 380), fill='#7a2c0e')
    im = Image.blend(im, brillo.filter(ImageFilter.GaussianBlur(120)), 1.0)
    d = ImageDraw.Draw(im)
    marca, ia = _fuente(46, 800), _fuente(46, 800)
    d.text((80, 64), 'Danos', font=marca, fill='#f5f1ec')
    d.text((80 + d.textlength('Danos ', font=marca), 64), 'IA', font=ia, fill='#f05b21')
    grande = _fuente(74, 800)
    y = 190
    for linea in (['Un asistente que', 'contesta tu ', 'y agenda tus citas']):
        x = 80
        d.text((x, y), linea, font=grande, fill='#f5f1ec')
        if linea == 'contesta tu ':
            d.text((x + d.textlength(linea, font=grande), y), 'WhatsApp', font=grande, fill='#ff9a5c')
        y += 88
    chico = _fuente(30, 600)
    d.ellipse((82, 512, 98, 528), fill='#25d366')
    d.text((112, 502), 'API oficial de WhatsApp Business  ·  Demostración sin costo  ·  Quito', font=chico, fill='#d8d1c9')
    d.text((80, 556), 'danosia.app', font=_fuente(28, 700), fill='#ff9a5c')
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    im.save(destino, 'PNG', optimize=True)


# ---------------------------------------------------------------- build
def main():
    import shutil
    os.makedirs(os.path.join(SITE, 'css'), exist_ok=True)
    shutil.copyfile(os.path.join(ASSETS, 'web.css'), os.path.join(SITE, 'css', 'web.css'))
    og = os.path.join(FUENTES_IMG, 'og-danosia.png')
    if not os.path.exists(og):
        crear_og(og)
    webp(og, os.path.join('img', 'og-danosia.jpg'), 1200, 630)
    escribir('/', portada())
    for r in datos.RUBROS:
        escribir(r['ruta'], pagina_rubro(r))
    escribir('/404.html', pagina_404())
    escribir('/robots.txt', robots_txt())
    escribir('/sitemap.xml', sitemap_xml())
    escribir('/llms.txt', llms_txt())
    print('portada OK')


if __name__ == '__main__':
    main()
