# -*- coding: utf-8 -*-
"""Arma danosia-web.zip (Dockerfile + nginx.conf + site/) para subirlo a Easypanel (Fuente › Subir).

Uso:  python -I empaquetar.py
"""
import os
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
dst = os.path.join(AQUI, 'danosia-web.zip')
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
    z.write('Dockerfile')
    z.write('nginx.conf')
    for r, _, fs in os.walk('site'):
        for f in fs:
            p = os.path.join(r, f)
            z.write(p, p.replace(os.sep, '/'))
print(os.path.getsize(dst) // 1024, 'KB')
