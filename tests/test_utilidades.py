import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build  # noqa: E402
import datos  # noqa: E402


class Utilidades(unittest.TestCase):
    def test_wa_link_numero_danos_y_tildes(self):
        u = build.wa_link('Hola, quiero agendar la demostración sin costo')
        self.assertTrue(u.startswith('https://wa.me/593999271863?text='))
        self.assertIn('demostraci%C3%B3n', u)
        self.assertNotIn('593983895981', u)

    def test_wa_link_enie(self):
        self.assertIn('a%C3%B1o', build.wa_link('Este año'))

    def test_pagina_rechaza_titulo_corto(self):
        with self.assertRaises(AssertionError):
            build.pagina('/', 'Corto', 'x' * 150, '<h1>a</h1>')

    def test_pagina_rechaza_descripcion_larga(self):
        with self.assertRaises(AssertionError):
            build.pagina('/', 'T' * 55, 'x' * 170, '<h1>a</h1>')

    def test_pagina_cabecera(self):
        h = build.pagina('/x/', 'T' * 55, 'D' * 150, '<h1>Hola</h1>')
        for s in ['lang="es-EC"', 'rel="canonical" href="https://danosia.app/x/"',
                  'og:image', 'twitter:card', 'index, follow', 'widget.js',
                  'Escríbenos y te respondemos al instante']:
            self.assertIn(s, h)
        self.assertNotIn('593983895981', h)

    def test_datos_sin_usted(self):
        texto = json.dumps([datos.CASOS, datos.FAQ_PORTADA, datos.RUBROS],
                           ensure_ascii=False).lower()
        for prohibido in ['usted', 'su negocio', 'escríbanos', 'partner', 'socio tecnológico']:
            self.assertNotIn(prohibido, texto)

    def test_cinco_rubros(self):
        self.assertEqual([r['ruta'] for r in datos.RUBROS],
                         ['/consultorios/', '/tiendas/', '/restaurantes/', '/talleres/', '/viveros/'])

class NombresPrivados(unittest.TestCase):
    def test_lee_un_nombre_por_linea_e_ignora_vacias(self):
        import tempfile
        import rubrica
        with tempfile.TemporaryDirectory() as d:
            ruta = os.path.join(d, 'nombres.txt')
            with open(ruta, 'w', encoding='utf-8') as f:
                f.write('Uno\n\n  Dos  \n# comentario\n')
            self.assertEqual(rubrica.nombres_privados(ruta), ['Uno', 'Dos'])

    def test_sin_archivo_devuelve_lista_vacia(self):
        import rubrica
        self.assertEqual(rubrica.nombres_privados('no/existe.txt'), [])


if __name__ == '__main__':
    unittest.main()
