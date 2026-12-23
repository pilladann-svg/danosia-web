import json
import os
import re
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build  # noqa: E402
import datos  # noqa: E402


def jsonld(h):
    return [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)]


class Portada(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.h = build.portada()

    def test_un_h1_con_whatsapp(self):
        self.assertEqual(self.h.count('<h1'), 1)
        h1 = re.search(r'<h1.*?</h1>', self.h, re.S).group(0)
        self.assertIn('Un asistente que contesta tu', h1)
        self.assertIn('agenda tus citas', h1)

    def test_capsula_confianza(self):
        self.assertIn('API oficial de WhatsApp Business', self.h)
        self.assertIn('Proveedor de tecnología aprobado por Meta', self.h)
        self.assertTrue(any('Empresa verificada por Meta' in r for _, r in datos.FAQ_PORTADA))
        self.assertNotIn('Partner', self.h)
        self.assertNotIn('socio tecnológico', self.h.lower())

    def test_cta_whatsapp_danos(self):
        self.assertGreaterEqual(self.h.count('href="https://wa.me/593999271863?text='), 3)
        self.assertNotIn('593983895981', self.h)

    def test_habla_con_danna_sin_js(self):
        m = re.search(r'<a [^>]*data-abrir-danna[^>]*>.*?</a>', self.h, re.S)
        self.assertIsNotNone(m)
        self.assertIn('href="https://wa.me/593999271863', m.group(0))
        self.assertIn('Habla con Danna', m.group(0))
        self.assertIn('cbw-fab', self.h)   # el script busca el botón del widget

    def test_faq_con_details(self):
        cuerpo = self.h.split('id="preguntas"', 1)[1]
        self.assertEqual(cuerpo.count('<details'), len(datos.FAQ_PORTADA))
        self.assertIn('FAQPage', [s.get('@type') for s in jsonld(self.h)])
        for p, r in datos.FAQ_PORTADA:
            self.assertIn(r.split(':')[0][:40], self.h)

    def test_casos_y_cifras(self):
        for c in ['10 solicitudes el 1.er mes', '90 ventas y 80 seguimientos',
                  'hasta 32 socios en seguimiento al día', 'pruébalo ahora']:
            self.assertIn(c, self.h)

    def test_sin_nombres_de_clientes(self):
        # La lista vive en privado/nombres-clientes.txt (fuera de git): el repo es público.
        import rubrica
        nombres = rubrica.nombres_privados()
        if not nombres:
            self.skipTest('sin privado/nombres-clientes.txt en este equipo')
        for n in nombres:
            self.assertNotIn(n.lower(), self.h.lower())

    def test_testimonios_ocultos(self):
        self.assertNotIn('id="testimonios"', self.h)
        with mock.patch.object(datos, 'TESTIMONIOS_REALES',
                               [{'texto': 'Me ahorra tiempo', 'quien': 'Ana', 'negocio': 'Tienda'}]):
            h2 = build.portada()
        self.assertIn('id="testimonios"', h2)
        self.assertIn('Me ahorra tiempo', h2)

    def test_secciones_en_orden(self):
        ids = ['problema', 'lo-que-recibes', 'a-medida', 'casos', 'como-trabajamos', 'distintos', 'preguntas']
        pos = [self.h.find(f'id="{i}"') for i in ids]
        self.assertNotIn(-1, pos)
        self.assertEqual(pos, sorted(pos))

    def test_anclas_viejas(self):
        # enlaces de las páginas legales y de Instagram: /#servicios y /#contacto
        self.assertIn('id="servicios"', self.h)
        self.assertIn('id="contacto"', self.h)

    def test_jsonld_negocio(self):
        s = {x.get('@type'): x for x in jsonld(self.h)}
        self.assertIn('ProfessionalService', s)
        neg = s['ProfessionalService']
        self.assertIn('Quito', json.dumps(neg.get('areaServed'), ensure_ascii=False))
        self.assertNotIn('streetAddress', json.dumps(neg))
        self.assertIn('Service', s)

    def test_sin_emojis_en_textos(self):
        visible = re.sub(r'<script.*?</script>', '', self.h, flags=re.S)
        visible = re.sub(r'<span class="lbl">.*?</span>', '', visible, flags=re.S)
        self.assertIsNone(re.search('[\U0001F300-\U0001FAFF]', visible))


if __name__ == '__main__':
    unittest.main()
