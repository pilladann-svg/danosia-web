import json
import os
import re
import sys
import unittest
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build  # noqa: E402
import datos  # noqa: E402
import rubrica  # noqa: E402


def jsonld(h):
    return [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)]


class Rubros(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paginas = {r['ruta']: build.pagina_rubro(r) for r in datos.RUBROS}
        cls.portada = build.portada()

    def test_h1_local(self):
        for r in datos.RUBROS:
            with self.subTest(r['ruta']):
                h = self.paginas[r['ruta']]
                self.assertEqual(h.count('<h1'), 1)
                self.assertIn('en Quito', re.search(r'<h1.*?</h1>', h, re.S).group(0))

    def test_palabras(self):
        for r in datos.RUBROS:
            with self.subTest(r['ruta']):
                self.assertGreater(rubrica.palabras(self.paginas[r['ruta']]), 300)

    def test_texto_propio(self):
        for r in datos.RUBROS:
            with self.subTest(r['ruta']):
                lead = re.search(r'<p class="lead">(.*?)</p>', self.paginas[r['ruta']], re.S).group(1)
                otras = [h for k, h in self.paginas.items() if k != r['ruta']] + [self.portada]
                for h in otras:
                    self.assertNotIn(lead, h)

    def test_wa_con_rubro(self):
        for r in datos.RUBROS:
            with self.subTest(r['ruta']):
                self.assertIn(f'href="https://wa.me/593999271863?text={quote(r["wa_texto"])}"',
                              self.paginas[r['ruta']])

    def test_migas_y_faq(self):
        for r in datos.RUBROS:
            with self.subTest(r['ruta']):
                h = self.paginas[r['ruta']]
                s = {x['@type']: x for x in jsonld(h)}
                self.assertIn('FAQPage', s)
                migas = [i['name'] for i in s['BreadcrumbList']['itemListElement']]
                self.assertEqual(migas, ['Inicio', r['nombre']])
                self.assertEqual(h.split('class="wrap sec faq"', 1)[1].count('<details>'), len(r['faq']))

    def test_caso_existente(self):
        titulos = {c['titulo']: c for c in datos.CASOS}
        for r in datos.RUBROS:
            with self.subTest(r['ruta']):
                self.assertIn(r['caso'], titulos)
                self.assertIn(build.e(titulos[r['caso']]['texto']), self.paginas[r['ruta']])
                if r.get('caso2'):
                    self.assertIn(build.e(titulos[r['caso2']]['texto']), self.paginas[r['ruta']])

    def test_h2_pregunta(self):
        for r in datos.RUBROS:
            with self.subTest(r['ruta']):
                h2 = re.findall(r'<h2[^>]*>(.*?)</h2>', self.paginas[r['ruta']], re.S)
                self.assertGreaterEqual(sum(1 for t in h2 if t.strip().endswith('?')), 2)

    def test_menu_lista_rubros(self):
        h = self.paginas['/viveros/']
        for r in datos.RUBROS:
            self.assertIn(f'href="{r["ruta"]}"', h)


if __name__ == '__main__':
    unittest.main()
