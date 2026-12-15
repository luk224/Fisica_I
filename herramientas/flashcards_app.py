"""Genera `temas/estudiar.html`: las flashcards una a una en pantalla (móvil, tablet o PC), con modos de estudio y progreso local.

  python herramientas/flashcards_app.py

Usa las mismas tarjetas que la versión imprimible (`contenido/flashcards/*.json`); la lógica está en `assets/estudiar.js`.
"""
import json

from flashcards import RAIZ, cargar, validar
from pagina_extra import pagina

CSS = """
.fa-panel{display:flex;flex-wrap:wrap;gap:8px 14px;border:1px solid var(--bd);border-radius:12px;background:var(--card);padding:12px 14px;margin:.8em 0;font:14px var(--sans)}
.fa-panel label{display:flex;flex-direction:column;gap:3px;font-weight:600;font-size:12px;color:var(--mut);flex:1 1 140px}
.fa-panel select{font:15px var(--sans);padding:7px 8px;border-radius:8px;border:1px solid var(--bd);background:var(--bg);color:var(--fg);width:100%}
.fa-linea{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;font:13.5px var(--sans);color:var(--mut);margin:.4em 0}
.fa-linea b{color:var(--fg)}
.fa-bar{height:6px;border-radius:3px;background:var(--bd);overflow:hidden;margin:.3em 0 .9em}
.fa-bar div{height:100%;width:0;background:var(--acc);transition:width .25s}
.fa-card{box-sizing:border-box;min-height:min(52vh,480px);display:flex;flex-direction:column;border:2px solid var(--bd);border-radius:18px;background:var(--card);padding:14px 20px 12px;cursor:pointer;user-select:none;-webkit-user-select:none;touch-action:pan-y;box-shadow:0 4px 18px rgba(0,0,0,.12);transition:background .15s,border-color .15s;backface-visibility:hidden}
.fa-card.vuelta{border-color:var(--acc);background:color-mix(in srgb,var(--acc) 7%,var(--card))}
.fa-cab{display:flex;justify-content:space-between;font:600 12px var(--sans);text-transform:uppercase;letter-spacing:.07em;color:var(--mut);border-bottom:1px solid var(--bd);padding-bottom:8px}
.fa-cuerpo{flex:1;display:flex;align-items:center;justify-content:center;padding:14px 0;overflow:auto}
.fa-txt{width:100%;font:calc(1.2rem*var(--tam,1))/1.45 var(--sans);text-align:left}
.fa-card:not(.vuelta) .fa-txt{font-weight:600;text-align:center;font-size:calc(1.35rem*var(--tam,1))}
.fa-card.calc .fa-txt{font-size:calc(1.02rem*var(--tam,1));line-height:1.65}
.fa-card.calc:not(.vuelta) .fa-txt{font-size:calc(1.12rem*var(--tam,1));text-align:left}
.fa-pie{display:flex;justify-content:space-between;font:12px var(--sans);color:var(--mut)}
.fa-acc{display:flex;gap:10px;margin:.9em 0 .4em}
.fa-acc button{flex:1;font:600 16px var(--sans);padding:14px 10px;border-radius:12px;border:2px solid var(--bd);background:var(--card);color:var(--fg);cursor:pointer;min-height:52px}
#fa-girar{background:var(--acc);border-color:var(--acc);color:#fff}
.fa-card.vuelta~.fa-acc #fa-girar{background:var(--card);color:var(--acc)}
#fa-no{border-color:#c0392b;color:#c0392b}#fa-si{border-color:#1e8449;color:#1e8449}
#fa-no[hidden],#fa-si[hidden]{display:none}
.fa-acc{position:sticky;bottom:0;background:var(--bg);padding:8px 0;z-index:5}
.fa-nav{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;margin:.5em 0}
.fa-nav button,#fa-fin button{font:14px var(--sans);padding:8px 14px;border-radius:9px;border:1px solid var(--bd);background:var(--card);color:var(--fg);cursor:pointer}
#fa-fin{text-align:center;border:2px dashed var(--bd);border-radius:18px;padding:30px 16px;font:17px var(--sans)}
.fa-ayuda{font:13.5px/1.5 var(--sans);color:var(--mut)}
@media(max-width:560px){.fa-card{padding:12px 14px}.hero{display:none}}
@media print{.fa-panel,.fa-acc,.fa-nav{display:none}}
"""


def opciones(l, sel=None):
    return ''.join(f'<option value="{v}">{t}</option>' for v, t in l)


def generar():
    tarjetas = cargar()
    validar(tarjetas)
    datos = json.dumps([{**c, 'ref': c.get('ref', '')} for c in tarjetas], ensure_ascii=False).replace('</', '<\\/')
    temas = [('0', 'Todo el temario'), ('m1', 'Módulo 1 · temas 1-5'), ('m2', 'Módulo 2 · temas 6-11'), ('m3', 'Módulo 3 · temas 12-16'), ('m4', 'Módulo 4 · temas 17-20')] \
        + [(str(n), f'Solo tema {n}') for n in range(1, 21)]
    panel = ('<details class="fa-panel-d"><summary style="cursor:pointer;font:600 14px var(--sans)">Ajustes de estudio</summary>\n<div class="fa-panel">\n'
             '<label>Modo<select id="fa-modo">' + opciones([('azar', 'Al azar'), ('prio', 'Lo que más cae primero'), ('tema', 'Por tema, en orden'), ('dificiles', 'Las que más fallo primero')]) + '</select></label>\n'
             '<label>Prioridad<select id="fa-prio">' + opciones([('1', 'Solo ●●● (lo que más cae)'), ('2', '●●● y ●●'), ('3', 'Todas')]) + '</select></label>\n'
             '<label>Qué estudiar<select id="fa-tema">' + opciones(temas) + '</select></label>\n'
             '<label>Estado<select id="fa-estado">' + opciones([('todas', 'Todas'), ('pend', 'Sin dominar'), ('falladas', 'Solo las que he fallado')]) + '</select></label>\n'
             '<label>Empezar por<select id="fa-sentido">' + opciones([('qa', 'Pregunta → respuesta'), ('aq', 'Respuesta → pregunta')]) + '</select></label>\n'
             '</div></details>\n'
             '<div class="fa-linea"><span id="fa-stats"></span><span id="fa-global"></span></div>\n<div class="fa-bar"><div id="fa-barra"></div></div>\n')
    app = ('<div id="fa-card" class="fa-card" role="button" tabindex="0" aria-live="polite"></div>\n'
           '<div id="fa-fin" hidden><p></p><button id="fa-mezclar" type="button">↻ Otra serie</button> <button id="fa-repetir" type="button" hidden>Repasar las falladas</button></div>\n'
           '<div class="fa-acc" id="fa-botones"><button id="fa-no" type="button">✗ A repasar</button><button id="fa-girar" type="button">Ver respuesta</button><button id="fa-si" type="button">✓ La sé</button></div>\n'
           '<div class="fa-nav"><button id="fa-prev" type="button">← Anterior</button><span><button id="fa-menos" type="button" aria-label="Letra más pequeña">A−</button> <button id="fa-mas" type="button" aria-label="Letra más grande">A+</button></span><button id="fa-sig" type="button">Saltar →</button></div>\n'
           '<p class="fa-ayuda">Toca la tarjeta (o pulsa Espacio) para ver la respuesta. Después marca <b>✓ La sé</b> o <b>✗ A repasar</b>: las que falles vuelven a salir en la misma serie. '
           'En el móvil también puedes deslizar (derecha = la sé, izquierda = a repasar). Teclado: ← → navegar, 1 / J a repasar, 2 / K la sé. '
           'El progreso se guarda solo en este dispositivo. <button id="fa-reiniciar" type="button" style="font:13px var(--sans);padding:3px 9px;border-radius:7px;border:1px solid var(--bd);background:var(--card);color:var(--mut);cursor:pointer">Borrar progreso</button></p>\n'
           f'<script type="application/json" id="fc-datos">{datos}</script>\n<script defer src="../assets/estudiar.js"></script>\n')
    hero = ('<header class="hero">\n  <div class="kick">Repaso</div>\n  <h1>Estudiar con flashcards</h1>\n'
            f'  <p>{len(tarjetas)} tarjetas de lo que más cae en examen, una a una, desde cualquier dispositivo. <a href="flashcards.html">Versión para imprimir →</a></p>\n</header>\n')
    return pagina('Física I · Estudiar flashcards', hero, panel + app,
                  'Tarjetas de contenido/flashcards/ (fuente principal: U, Sears-Zemansky vol. 1, y exámenes reales). Página generada.', 'estudiar.html', CSS)


if __name__ == '__main__':
    print('OK', generar().relative_to(RAIZ))
