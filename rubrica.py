# -*- coding: utf-8 -*-
"""Lectura de una página HTML para la rúbrica SEO/AEO (la usan revisar.py y las pruebas)."""
import os
import re
from html.parser import HTMLParser


class Lector(HTMLParser):
    def __init__(s):
        super().__init__()
        s.h = []; s.imgs = []; s.links = []; s.ld = []; s._ld = False; s.txt = []
        s._skip = 0; s.title = ''; s._t = False; s.meta = {}; s.lang = None

    def handle_starttag(s, t, a):
        a = dict(a)
        if t == 'html': s.lang = a.get('lang')
        if t in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'): s.h.append(int(t[1]))
        if t == 'img': s.imgs.append(a)
        if t == 'a': s.links.append(a.get('href', ''))
        if t == 'script' and a.get('type') == 'application/ld+json': s._ld = True; s.ld.append('')
        if t in ('style', 'script'): s._skip += 1
        if t == 'title': s._t = True
        if t == 'meta': s.meta[a.get('name') or a.get('property')] = a.get('content')
        if t == 'link' and a.get('rel') == 'canonical': s.meta['canonical'] = a.get('href')

    def handle_endtag(s, t):
        if t in ('style', 'script'): s._skip -= 1; s._ld = False
        if t == 'title': s._t = False

    def handle_data(s, d):
        if s._ld: s.ld[-1] += d
        elif s._t: s.title += d
        elif not s._skip: s.txt.append(d)


def leer(html):
    p = Lector()
    p.feed(html)
    return p


def palabras(html):
    """Palabras de texto visible (sin <script> ni <style>)."""
    return len(re.findall(r'\w+', ' '.join(leer(html).txt)))


PRIVADOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'privado', 'nombres-clientes.txt')


def nombres_privados(ruta=PRIVADOS):
    """Nombres de clientes que nunca deben salir en la web. El archivo está fuera de git."""
    if not os.path.exists(ruta):
        return []
    with open(ruta, encoding='utf-8') as f:
        return [x.strip() for x in f if x.strip() and not x.strip().startswith('#')]
