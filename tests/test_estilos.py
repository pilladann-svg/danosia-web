import hashlib
import os
import re
import subprocess
import sys
import tempfile
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
import build  # noqa: E402

SITE = os.path.join(RAIZ, 'site')
INTACTAS = ['site/privacidad/index.html', 'site/terminos/index.html', 'site/eliminacion-de-datos/index.html',
            'site/conectar/index.html', 'site/styles.css', 'site/favicon.svg']


def sha(b):
    return hashlib.sha256(b.replace(b'\r\n', b'\n')).hexdigest()


def leer(rel):
    with open(os.path.join(RAIZ, rel), 'rb') as f:
        return f.read()


class Estilos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.antes = {r: sha(leer(r)) for r in INTACTAS}
        build.main()
        cls.paginas = {}
        for r, _, fs in os.walk(SITE):
            for f in fs:
                if f.endswith('.html'):
                    with open(os.path.join(r, f), encoding='utf-8') as fh:
                        cls.paginas[os.path.join(r, f)] = fh.read()

    def test_media_celular(self):
        with open(os.path.join(SITE, 'css', 'web.css'), encoding='utf-8') as f:
            css = f.read()
        m = re.search(r'@media \(max-width: 720px\)\{(.*?)\n\}', css, re.S)
        self.assertIsNotNone(m)
        bloque = m.group(1)
        self.assertIn('.cmp thead{display:none}', bloque)     # tabla en filas apiladas
        self.assertIn('.js .menu-btn{display:block}', bloque)  # menú pasa a botón
        self.assertIn('.js .m{display:none}', bloque)

    def test_pesos(self):
        grandes = [(os.path.relpath(os.path.join(r, f), SITE), os.path.getsize(os.path.join(r, f)))
                   for r, _, fs in os.walk(SITE) for f in fs if os.path.getsize(os.path.join(r, f)) > 120 * 1024]
        self.assertEqual(grandes, [])

    def test_img_con_medidas(self):
        for ruta, h in self.paginas.items():
            imgs = re.findall(r'<img\b[^>]*>', h)
            for i, img in enumerate(imgs):
                with self.subTest(ruta=ruta, img=img[:60]):
                    for attr in ('width="', 'height="'):
                        self.assertIn(attr, img)
                    self.assertRegex(img, r'alt="[^"]+"')
                    if 'class="hero-img' in img:
                        self.assertIn('fetchpriority="high"', img)
                    else:
                        self.assertIn('loading="lazy"', img)

    def test_panel_portada_recto_y_nitido(self):
        # En PC el panel del CRM iba girado en 3D (perspective + rotate): el navegador suaviza el
        # texto girado y se ve borroso y torcido. Debe ir recto y los nombres en una sola línea.
        with open(os.path.join(RAIZ, 'assets', 'web.css'), encoding='utf-8') as f:
            css = f.read()
        reglas = {}
        for sel, decl in re.findall(r'([^{}@]+)\{([^{}]*)\}', css):
            reglas.setdefault(sel.strip(), decl)  # la regla base (la primera), no la del celular
        self.assertNotRegex(reglas['.screen'], r'rotate|perspective')
        pc = re.search(r'@media \(min-width: 721px\)\{(.*?)\n\}', css, re.S)
        self.assertIsNotNone(pc)  # lo nuevo va solo en PC: el celular queda como antes (pedido de Dan)
        self.assertRegex(pc.group(1), r'\.lead-c\{[^}]*white-space:nowrap')

    def test_ejemplos_sin_texto_gris(self):
        # Las pantallitas (.ui) van dentro de .feat: una regla ".feat p" con color las pinta de gris
        # sobre fondo claro (PageSpeed: contraste insuficiente). El texto de la tarjeta va en .feat .tx.
        with open(os.path.join(RAIZ, 'assets', 'web.css'), encoding='utf-8') as f:
            css = f.read()
        for sel, decl in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
            for s in sel.split(','):
                with self.subTest(selector=s.strip()):
                    self.assertFalse(re.fullmatch(r'\.feat (p|span|b)', s.strip()) and 'color' in decl)

    def test_aria_label_con_rol(self):
        # aria-label solo en elementos que lo admiten: a, button, nav, o con role explícito
        for ruta, h in self.paginas.items():
            for m in re.finditer(r'<(\w+)\b([^>]*\baria-label="[^"]*"[^>]*)>', h):
                with self.subTest(ruta=ruta, el=m.group(0)[:70]):
                    self.assertTrue(m.group(1) in ('a', 'button', 'nav', 'iframe', 'input') or 'role="' in m.group(2))

    def test_og(self):
        from PIL import Image
        with Image.open(os.path.join(SITE, 'img', 'og-danosia.jpg')) as im:
            self.assertEqual(im.size, (1200, 630))

    def test_webp(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as d:
            origen = os.path.join(d, 'x.png')
            Image.new('RGB', (900, 600), '#f05b21').save(origen)
            tam = build.webp(origen, os.path.join(d, 'sal', 'x.webp'), 400, 300)
            self.assertEqual(tam, (400, 300))
            with Image.open(os.path.join(d, 'sal', 'x.webp')) as im:
                self.assertEqual((im.format, im.size), ('WEBP', (400, 300)))

    def test_legales_intactas(self):
        for r in INTACTAS:
            with self.subTest(r):
                self.assertEqual(sha(leer(r)), self.antes[r])
                git = subprocess.run(['git', 'show', f'HEAD:{r}'], cwd=RAIZ, capture_output=True, check=True).stdout
                self.assertEqual(sha(leer(r)), sha(git))


if __name__ == '__main__':
    unittest.main()
