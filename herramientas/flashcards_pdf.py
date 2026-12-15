"""Genera los PDF de las flashcards (`temas/flashcards_doble_cara.pdf` y `flashcards_plegar.pdf`) con Chromium sin interfaz.

  python herramientas/flashcards_pdf.py

Hay que ejecutarlo tras cambiar las tarjetas (no lo llama construir.py). Sirven para imprimir desde el móvil.
"""
import pathlib
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'pruebas'))
from comun import chrome  # noqa: E402

for modo, nombre in (('doble', 'flashcards_doble_cara.pdf'), ('plegar', 'flashcards_plegar.pdf')):
    url = f'file://{RAIZ}/temas/flashcards.html?prio=2&modulo=0&modo={modo}&orden=tema'
    subprocess.run([chrome(), '--headless', '--no-sandbox', '--disable-gpu', '--virtual-time-budget=15000', '--no-pdf-header-footer',
                    f'--print-to-pdf={RAIZ / "temas" / nombre}', url], check=True, capture_output=True)
    print('OK', nombre)
