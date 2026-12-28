import os
import re
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
import build  # noqa: E402
import datos  # noqa: E402


class Seo(unittest.TestCase):
    def test_robots(self):
        t = build.robots_txt()
        for bot in ['GPTBot', 'ClaudeBot', 'PerplexityBot', 'Google-Extended']:
            self.assertRegex(t, rf'User-agent: {bot}\s*\nAllow: /')
        self.assertIn('Sitemap: https://danosia.app/sitemap.xml', t)

    def test_sitemap(self):
        t = build.sitemap_xml()
        locs = re.findall(r'<loc>(.*?)</loc>', t)
        esperadas = ['/', *[r['ruta'] for r in datos.RUBROS], '/privacidad/', '/terminos/', '/eliminacion-de-datos/']
        for ruta in esperadas:
            self.assertIn('https://danosia.app' + ruta, locs)
        self.assertNotIn('https://danosia.app/conectar/', locs)

    def test_llms(self):
        t = build.llms_txt()
        self.assertTrue(t.startswith('# Danos IA'))
        self.assertIn('asistente', t.lower())
        self.assertIn('demostración y diagnóstico sin costo', t)
        for r in datos.RUBROS:
            self.assertIn('https://danosia.app' + r['ruta'], t)

    def test_404(self):
        h = build.pagina_404()
        self.assertEqual(h.count('<h1'), 1)
        self.assertIn('noindex', h)
        self.assertIn('href="/"', h)
        self.assertIn('wa.me/593999271863', h)

    def test_nginx_404(self):
        with open(os.path.join(RAIZ, 'nginx.conf'), encoding='utf-8') as f:
            conf = f.read()
        self.assertIn('error_page 404 /404.html;', conf)
        self.assertNotIn('error_page 404 /index.html;', conf)

    def test_nginx_una_sola_direccion(self):
        # Search Console (27-dic): "Duplicada sin canónica" porque www servía las mismas páginas,
        # y /consultorios redirigía a http:// (el proxy termina el https) antes de volver a https.
        with open(os.path.join(RAIZ, 'nginx.conf'), encoding='utf-8') as f:
            conf = f.read()
        self.assertRegex(conf, r'if \(\$host = www\.danosia\.app\) \{\s*return 301 https://danosia\.app\$request_uri;\s*\}')
        self.assertIn('absolute_redirect off;', conf)


if __name__ == '__main__':
    unittest.main()
