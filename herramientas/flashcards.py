"""Genera `temas/flashcards.html`: tarjetas de repaso para imprimir en A4 y recortar.

  python herramientas/flashcards.py

Las tarjetas están en `contenido/flashcards/*.json` (lista de {t, tipo, p, q, a, ref}); no se edita el HTML.
La maquetación (hojas 2×4, doble cara o tiras para plegar, filtros) la hace `assets/flashcards.js` en el navegador.
"""
import json
import pathlib

from pagina_extra import pagina

RAIZ = pathlib.Path(__file__).resolve().parent.parent
TIPOS = {'formula', 'concepto', 'metodo', 'teoria', 'cuestion', 'error', 'ejemplo'}
MAX_Q, MAX_A = 140, 300

CSS = """
.fc-panel{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:end;border:1px solid var(--bd);border-radius:12px;background:var(--card);padding:14px 16px;margin:1em 0;font:14px var(--sans)}
.fc-panel label{display:flex;flex-direction:column;gap:3px;font-weight:600;font-size:12.5px;color:var(--mut)}
.fc-panel select{font:14px var(--sans);padding:5px 8px;border-radius:8px;border:1px solid var(--bd);background:var(--bg);color:var(--fg)}
.fc-panel fieldset{border:0;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:4px 12px}
.fc-panel fieldset legend{font-weight:600;font-size:12.5px;color:var(--mut);padding:0;margin-bottom:3px}
.fc-panel fieldset label{flex-direction:row;align-items:center;gap:5px;font-weight:400;color:var(--fg);font-size:16px}
.fc-panel button{font:600 14px var(--sans);padding:8px 16px;border-radius:9px;border:0;background:var(--acc);color:#fff;cursor:pointer}
#fc-cuenta{font:600 14px var(--sans);margin:.2em 0 1em}
.fc-ayuda{font:14px/1.5 var(--sans)}
.fc-ayuda li{margin:.25em 0}
#fc-hojas{display:flex;flex-direction:column;align-items:center;gap:18px;overflow-x:auto;padding-bottom:10px}
.hoja{box-sizing:border-box;width:210mm;height:296mm;overflow:hidden;flex:none;background:#fff;color:#111;box-shadow:0 2px 12px rgba(0,0,0,.25);display:grid;grid-template-columns:repeat(2,100mm);grid-auto-rows:70mm;justify-content:center;align-content:center;position:relative}
.hoja.dorso::before{content:"DORSO · voltear por el lado largo";position:absolute;top:2.5mm;left:0;right:0;text-align:center;font:6.5pt sans-serif;color:#999}
.hoja.tiras{grid-template-columns:repeat(2,100mm)}
.tarjeta{box-sizing:border-box;width:100mm;height:70mm;border:.25mm dashed #888;display:flex;flex-direction:column;padding:3.2mm 4.2mm 2.4mm;font-family:"Segoe UI",system-ui,sans-serif;line-height:1.28;overflow:hidden;background:#fff}
.tarjeta.respuesta{background:#f1f1f1}
.tarjeta.vacia{border:0;background:none}
.tarjeta .cab{display:flex;justify-content:space-between;font:600 7pt/1 "Segoe UI",system-ui,sans-serif;text-transform:uppercase;letter-spacing:.06em;color:#444;border-bottom:.3mm solid #444;padding-bottom:1.3mm}
.tarjeta .pr{letter-spacing:.1em;font-size:6pt}
.tarjeta .cuerpo{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;overflow:hidden;padding:1.4mm 0;text-align:left}
.tarjeta.pregunta .cuerpo{text-align:center}
.tarjeta .txt{width:100%;font-size:16px}
.tarjeta.pregunta .txt{font-weight:600}
.tarjeta .pie{display:flex;justify-content:space-between;gap:3mm;font:6.5pt/1 "Segoe UI",system-ui,sans-serif;color:#666}
.tarjeta .pie span:nth-child(2){flex:1;text-align:center;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.tarjeta .katex{font-size:1em}
@media(max-width:900px){#fc-hojas{align-items:flex-start}.hoja{zoom:.5}}
@media print{
  @page{size:A4;margin:0}
  html,body{background:#fff!important}
  .topbar,.side-toc,.hero,.fc-panel,#fc-cuenta,.fc-ayuda,footer,.fc-nota{display:none!important}
  .layout,main{display:block!important;margin:0!important;padding:0!important;max-width:none!important;width:auto!important}
  #fc-hojas{display:block;gap:0;padding:0;overflow:visible}
  .hoja{box-shadow:none;margin:0;zoom:1!important;transform:none;height:282mm;width:200mm;align-content:start;break-inside:avoid;page-break-inside:avoid;overflow:hidden}
  .hoja+.hoja{break-before:page;page-break-before:always}
  .tarjeta,.tarjeta.respuesta{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
"""

AYUDA = """
<div class="fc-ayuda"><h2 id="uso">Cómo imprimirlas</h2>
<ol>
<li>Si tu navegador (sobre todo en iPhone) añade páginas en blanco al imprimir, descarga el PDF ya montado: <a href="flashcards_doble_cara.pdf">doble cara</a> o <a href="flashcards_plegar.pdf">tiras para plegar</a> (prioridad ●●● y ●●, todo el temario), y se imprime desde Archivos.</li>
<li>Elige qué tarjetas quieres (prioridad, módulo, tipos) y el modo. Las tarjetas ●●● son las de mayor prioridad de examen.</li>
<li><b>Doble cara (recomendado):</b> imprime en A4 con «impresión a doble cara, voltear por el lado largo». Cada hoja de preguntas lleva detrás su hoja de respuestas (las columnas ya van invertidas para que coincidan). Márgenes: «Ninguno» o «Predeterminado», escala 100 %.</li>
<li><b>Sin impresión a doble cara:</b> elige «Tiras para plegar»: cada tira lleva pregunta a la izquierda y respuesta a la derecha; recorta, dobla por la mitad y pega.</li>
<li>Recorta por las líneas discontinuas (guillotina o tijeras): salen tarjetas de 100×70 mm.</li>
<li>Úsalas así: lee la pregunta, di la respuesta en voz alta y compara. Las que falles van a un montón aparte para repasar primero.</li>
</ol></div>
"""


def cargar():
    tarjetas = []
    for f in sorted((RAIZ / 'contenido' / 'flashcards').glob('*.json')):
        tarjetas += json.loads(f.read_text(encoding='utf8'))
    return tarjetas


def validar(tarjetas):
    for i, c in enumerate(tarjetas):
        assert set(c) >= {'t', 'tipo', 'p', 'q', 'a'}, (i, c)
        assert 1 <= c['t'] <= 20 and c['tipo'] in TIPOS and c['p'] in (1, 2, 3), (i, c)
        assert c['q'].strip() and c['a'].strip(), (i, c)


def generar():
    tarjetas = cargar()
    validar(tarjetas)
    datos = json.dumps([{**c, 'ref': c.get('ref', '')} for c in tarjetas], ensure_ascii=False).replace('</', '<\\/')
    panel = ('<div class="fc-panel">\n'
             '<label>Prioridad<select id="fc-prio"><option value="1">Solo ●●● (lo que más cae)</option><option value="2" selected>●●● y ●● (recomendado)</option><option value="3">Todas</option></select></label>\n'
             '<label>Módulo<select id="fc-modulo"><option value="0">Todo el temario</option><option value="1">Módulo 1 · temas 1-5</option><option value="2">Módulo 2 · temas 6-11</option>'
             '<option value="3">Módulo 3 · temas 12-16</option><option value="4">Módulo 4 · temas 17-20</option></select></label>\n'
             '<label>Modo<select id="fc-modo"><option value="doble">Doble cara (8 por hoja)</option><option value="plegar">Tiras para plegar (4 por hoja)</option></select></label>\n'
             '<label>Orden<select id="fc-orden"><option value="tema">Por tema</option><option value="azar">Al azar</option></select></label>\n'
             '<fieldset id="fc-tipos"><legend>Tipos</legend>'
             + ''.join(f'<label><input type="checkbox" value="{k}" checked> {v}</label>' for k, v in
                       [('formula', 'Fórmulas'), ('metodo', 'Métodos'), ('teoria', 'Teoría'), ('cuestion', 'Cuestiones'), ('concepto', 'Conceptos'), ('error', 'Errores'), ('ejemplo', 'Ejemplos')])
             + '</fieldset>\n<button id="fc-imprimir" type="button">🖨 Imprimir / PDF</button>\n</div>\n'
             '<p id="fc-cuenta" role="status"></p>\n')
    cuerpo = (panel + '<div id="fc-hojas"></div>\n' + AYUDA
              + f'<script type="application/json" id="fc-datos">{datos}</script>\n<script defer src="../assets/flashcards.js"></script>\n')
    hero = ('<header class="hero">\n  <div class="kick">Repaso</div>\n  <h1>Flashcards para imprimir y recortar</h1>\n'
            f'  <p>{len(tarjetas)} tarjetas A4 elegidas por lo que más cae en examen: fórmulas y cuándo usarlas, métodos por tipo de enunciado, '
            'preguntas de teoría con su guion, cuestiones cortas y errores típicos.</p>\n</header>\n')
    return pagina('Física I · Flashcards', hero, cuerpo,
                  'Tarjetas generadas desde contenido/flashcards/ (fuente principal: U, Sears-Zemansky vol. 1, y exámenes reales).', 'flashcards.html', CSS)


if __name__ == '__main__':
    print('OK', generar().relative_to(RAIZ))
