"""Ninguna fórmula sin decir qué es cada letra: cada caja de teoría con fórmulas, cada ejercicio y cada tabla de fórmulas
llevan su línea «Donde» (herramientas/donde.py), con todos los símbolos definidos y al día."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from comun import CONTENIDO, RAIZ  # noqa: E402
sys.path.insert(0, str(RAIZ / 'herramientas'))
import donde  # noqa: E402

TEMAS = sorted(int(f.parent.name.split('_')[1]) for f in CONTENIDO.glob('tema_*/simbolos.json'))


class Donde(unittest.TestCase):
    def test_simbolos_definidos_y_lineas_al_dia(self):
        glos = donde.cargar_glosario()
        for n in TEMAS:
            with self.subTest(tema=n):
                faltan, cambian = donde.trabajar(n, glos, escribir=False)
                self.assertFalse(faltan, f'símbolos sin definir en el tema {n} (añadirlos a contenido/tema_{n:02d}/simbolos.json): {faltan}')
                self.assertFalse(cambian, f'«Donde» desactualizado en {[str(c.relative_to(RAIZ)) for c in cambian]}: ejecutar python herramientas/donde.py {n}')


if __name__ == '__main__':
    unittest.main()
