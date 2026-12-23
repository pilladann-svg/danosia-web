# -*- coding: utf-8 -*-
"""Revisa el sitio generado contra la rúbrica SEO/AEO (lo que se puede medir sin publicar).

Uso:  python -I revisar.py     (sale con código 0 si todo cumple)
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import datos  # noqa: E402
import rubrica  # noqa: E402

SITE = os.path.join(AQUI, 'site')
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
GENERADAS = {'/', '/404.html', *[r['ruta'] for r in datos.RUBROS]}
PROHIBIDAS = ['usted', 'su negocio', 'escríbanos', 'partner', 'socio tecnológico', '593983895981']

paginas = [os.path.join(r, f) for r, _, fs in os.walk(SITE) for f in fs if f.endswith('.html')]
problemas = 0
for ruta in sorted(paginas):
    rel = '/' + os.path.relpath(ruta, SITE).replace('\\', '/').replace('index.html', '')
    with open(ruta, encoding='utf-8') as f:
        h = f.read()
    p = rubrica.leer(h)
    palabras = rubrica.palabras(h)
    saltos = [f'h{a}->h{b}' for a, b in zip(p.h, p.h[1:]) if b > a + 1]
    sin_alt = [i.get('src') for i in p.imgs if not i.get('alt')]
    tipos = []
    for x in p.ld:
        try:
            tipos.append(json.loads(x)['@type'])
        except Exception as ex:
            tipos.append(f'ERROR {ex}')
    rotos = []
    for l in p.links:
        if l.startswith('/') and not l.startswith('//'):
            dest = os.path.join(SITE, l.split('#')[0].split('?')[0].strip('/'))
            if not (os.path.isfile(dest) or os.path.isfile(os.path.join(dest, 'index.html'))):
                rotos.append(l)
    flags = []
    if p.h.count(1) != 1: flags.append(f'H1={p.h.count(1)}')
    if saltos: flags.append('saltos ' + ','.join(saltos))
    if sin_alt: flags.append(f'sin alt {sin_alt}')
    if rotos: flags.append(f'rotos {rotos}')
    if not p.lang: flags.append('sin lang')
    if any(str(t).startswith('ERROR') for t in tipos): flags.append('JSON-LD inválido')
    if rel in GENERADAS:
        if palabras < 300 and rel != '/404.html': flags.append('pocas palabras')
        if not 50 <= len(p.title) <= 60: flags.append(f'title {len(p.title)}')
        if not 145 <= len(p.meta.get('description') or '') <= 160: flags.append('description')
        if 'wa.me/593999271863' not in h: flags.append('sin WhatsApp DANOS')
        texto = h.lower()
        malas = [x for x in PROHIBIDAS + [n.lower() for n in rubrica.nombres_privados()] if x in texto]
        if malas: flags.append(f'prohibido {malas}')
        if rel != '/404.html' and not p.meta.get('canonical'): flags.append('sin canonical')
    problemas += bool(flags)
    print(f"{rel:24} title={len(p.title):2} desc={len(p.meta.get('description') or ''):3} "
          f"palabras={palabras:5} ld={tipos} {'OK' if not flags else 'REVISAR: ' + '; '.join(flags)}")

grande = [(f, os.path.getsize(os.path.join(r, f)) // 1024) for r, _, fs in os.walk(SITE) for f in fs
          if os.path.getsize(os.path.join(r, f)) > 120 * 1024]
print('archivos > 120 KB:', grande or 'ninguno')
extras = [os.path.exists(os.path.join(SITE, x)) for x in ('robots.txt', 'sitemap.xml', 'llms.txt')]
print('robots/sitemap/llms:', extras)
sys.exit(1 if problemas or grande or not all(extras) else 0)
