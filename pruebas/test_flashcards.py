"""Flashcards (contenido/flashcards/*.json → temas/flashcards.html): formato, límites de tamaño, citas y regla 8 bis."""
import json
import re
import sys
import unittest
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from comun import FIN_U, INICIO_U, RAIZ, leer  # noqa: E402

TIPOS = {'formula', 'concepto', 'metodo', 'teoria', 'cuestion', 'error', 'ejemplo'}
PROHIBIDO = re.compile(r'errata|el solucionario|la oficial|se equivoca|Lay\b|Stewart|Larson', re.I)


def tarjetas():
    out = []
    for f in sorted((RAIZ / 'contenido' / 'flashcards').glob('*.json')):
        out += json.loads(f.read_text(encoding='utf8'))
    return out


class Flashcards(unittest.TestCase):
    def test_formato_y_limites(self):
        t = tarjetas()
        self.assertGreater(len(t), 150)
        for i, c in enumerate(t):
            with self.subTest(i=i, q=c['q'][:40]):
                self.assertLessEqual(set(c), {'t', 'tipo', 'p', 'q', 'a', 'ref', 'calc'})
                self.assertIn(c['tipo'], TIPOS)
                self.assertIn(c['p'], (1, 2, 3))
                self.assertIn(c['t'], range(1, 21))
                mq, ma = (340, 860) if c.get('calc') else (160, 340)
                self.assertLessEqual(len(c['q']), mq)
                self.assertLessEqual(len(c['a']), ma)
                for k in 'qa':
                    self.assertEqual(c[k].count('$') % 2, 0, 'dólares sin cerrar')
                    self.assertNotIn('$$', c[k])
                    self.assertNotRegex(c[k], r'\\text\{[^}]*[·]', 'punto medio dentro de \\text')
                    self.assertNotRegex(c[k], r'<\s*[^a-zA-Z/!\s$\\]|[^\\]<\s', 'un «<» suelto se lee como etiqueta: usar \\lt')
                    self.assertNotRegex(c[k], PROHIBIDO)

    def test_cobertura_por_tema(self):
        por = {n: 0 for n in range(1, 21)}
        for c in tarjetas():
            por[c['t']] += 1
        for n, k in por.items():
            with self.subTest(tema=n):
                self.assertGreaterEqual(k, 5)

    def test_citas(self):
        md = leer(RAIZ / 'fuentes_txt' / 'examenes_por_tema.md')
        for c in tarjetas():
            ref = c.get('ref', '')
            with self.subTest(ref=ref):
                for m in re.finditer(r'U §[\d.]+ p\.(\d+)', ref):
                    p = int(m.group(1))
                    self.assertTrue(INICIO_U[c['t']] <= p <= FIN_U[c['t']], f'p.{p} fuera del tema {c["t"]}')
                m = re.match(r'Examen (.+?) P-\d', ref)
                if m:
                    self.assertIn(m.group(1).split(' (')[0].split(',')[0].strip()[:8], md)

    def test_pagina_actualizada(self):
        html = leer(RAIZ / 'temas' / 'flashcards.html')
        self.assertIn(f'{len(tarjetas())} tarjetas', html, 'regenerar con herramientas/flashcards.py')


if __name__ == '__main__':
    unittest.main()
