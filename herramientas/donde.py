#!/usr/bin/env python3
"""Línea «Donde:» con el significado de cada símbolo, escrita a partir de las fórmulas de cada unidad.

Regla de estudio: ninguna fórmula aparece sin decir qué es cada letra. Este script (re)escribe, de forma
idempotente, la línea `<p class="donde">` de:
  · cada caja de `tema.json` (def, thm, intu, tip, warn, ex) con símbolos en sus fórmulas, ejemplos o errores → tras la última fórmula en display (o al final);
  · cada ejercicio (`ejercicios/*.html`) → al final del cuadro «Fórmulas que vamos a usar»;
  · las tablas de fórmulas de las partes (`en5.html`, `chuleta-tabla.html`) → «Símbolos».

Los significados salen de `contenido/simbolos_comun.json` y de `contenido/tema_NN/simbolos.json`
(símbolo → definición; el del tema manda sobre el común):
  - clave `T_C`, `H_neta`…; si el valor es una lista, cada elemento es {"def": "...", "si": ["T_H"]}
    y se elige el primero cuyos símbolos `si` estén todos en la unidad (el último, sin `si`, es el de por defecto).
  - `"subs"`: significado de subíndices sueltos (f → «final»…), para componer `Q_{Cu}` = «calor del cobre».
Un comentario HTML `<!--def: L = calor latente-->` dentro de una unidad manda sobre el glosario (solo en ella).

Uso:  python herramientas/donde.py [N…] [--comprobar]
  sin argumentos: todos los temas con entrada en simbolos.json; --comprobar no escribe, solo informa
  de símbolos sin definir o líneas desactualizadas (lo usa pruebas/test_donde.py).
"""
import html as _html
import json
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CONTENIDO = RAIZ / 'contenido'
GLOSARIO = CONTENIDO / 'simbolos_comun.json'

GRIEGAS = {'alpha', 'beta', 'gamma', 'delta', 'epsilon', 'varepsilon', 'eta', 'theta', 'lambda', 'mu', 'nu', 'pi', 'rho', 'sigma',
           'tau', 'phi', 'varphi', 'omega', 'Omega', 'Phi', 'ell', 'Gamma', 'Sigma', 'kappa', 'xi', 'zeta', 'chi', 'psi'}
TRANSPARENTES = {'vec', 'hat', 'mathbf', 'boldsymbol', 'bar', 'overline', 'dot', 'ddot', 'boxed', 'displaystyle', 'mathit', 'tilde'}
BORRAR_ARGUMENTO = {'text', 'mathrm', 'operatorname', 'textbf', 'mbox', 'color', 'ce', 'underbrace', 'overbrace'}


def _quita_arg(s, cmd):
    """Quita `\\cmd{…}` con llaves balanceadas."""
    out, i = [], 0
    pat = '\\' + cmd
    while True:
        j = s.find(pat, i)
        if j < 0:
            out.append(s[i:])
            break
        k = j + len(pat)
        if k < len(s) and s[k].isalpha():
            out.append(s[i:k])
            i = k
            continue
        out.append(s[i:j])
        while k < len(s) and s[k] == ' ':
            k += 1
        if k < len(s) and s[k] == '{':
            nivel = 0
            while k < len(s):
                nivel += (s[k] == '{') - (s[k] == '}')
                k += 1
                if nivel == 0:
                    break
        i = k
        out.append(' ')
    return ''.join(out)


def _sub_norm(raw):
    s = raw.strip()
    if s.startswith('{') and s.endswith('}'):
        s = s[1:-1]
    s = re.sub(r'\\(?:text|mathrm|operatorname)\{([^{}]*)\}', r'\1', s)
    s = s.replace('\\acute o', 'ó').replace('\\acute e', 'é').replace('\\acute a', 'á').replace('\\acute i', 'í').replace('\\acute u', 'ú')
    s = re.sub(r'\\[ ,;:!]', '', s)
    s = s.replace('{', '').replace('}', '').replace('\\', '')
    return s.strip()


def segmentos_math(html):
    """Trozos de matemáticas (sin los delimitadores). Los `$$…$$` van primero."""
    trozos = []
    html = _html.unescape(html)
    resto = re.sub(r'\$\$(.+?)\$\$', lambda m: trozos.append(('d', m.group(1))) or ' ', html, flags=re.S)
    resto = re.sub(r'(?<!\\)\$([^$]+?)\$', lambda m: trozos.append(('i', m.group(1))) or ' ', resto, flags=re.S)
    return trozos


def simbolos_de(math):
    """Símbolos (clave normalizada) que aparecen en un trozo de LaTeX, en orden de aparición."""
    s = re.sub(r'_\s*\{\s*\\(?:text|mathrm)\{([^{}]*)\}\s*\}', r'_{\1}', math)   # _{\text{x}} → _{x}
    s = re.sub(r'_\s*\\(?:text|mathrm)\{([^{}]*)\}', r'_{\1}', s)                 # _\text{x} → _{x}
    s = re.sub(r'\\to\b', '→', s)                                  # flechas dentro de subíndices (F_{A→B})
    s = re.sub(r'\{\s*d\s*\}\s*\{\s*d(?=[A-Za-z\\])', '{ }{ ', s)   # operador derivada d/dx, no un símbolo
    for c in BORRAR_ARGUMENTO:
        s = _quita_arg(s, c)
    # unidades escritas sin \text tras una cifra («215\ J/(kg\cdot K)», «4{,}76\times10^4\ Pa»)
    s = re.sub(r'(?<=[0-9}])\\[ ,]\s*[A-Za-zµ]+(?:/\([^)]*\)|/[A-Za-z]+)?(?:\^\{?-?\d\}?)?', ' ', s)
    s = re.sub(r'\^\{?\\circ\}?\s*[CFK]?', ' ', s)           # °C, °F
    s = re.sub(r'\\(?:Delta|delta)\s*', '', s) if False else s
    s = re.sub(r'\\Delta\s*', 'Δ', s)                       # ΔT es un símbolo propio: variación de T
    s = re.sub(r'\\(?:left|right|big|Big|bigg|Bigg)\b', ' ', s)
    s = re.sub(r'\\(?:q?quad|,|;|:|!|\s)', ' ', s)
    s = re.sub(r'\\(?:dfrac|tfrac|frac|sqrt|sum|int|cdot|times|approx|Rightarrow|Longleftrightarrow|Leftrightarrow|to|propto|'
               r'pm|mp|lt|gt|le|ge|leq|geq|ne|neq|ln|log|exp|sin|cos|tan|arctan|arcsin|arccos|infty|partial|circ|ldots|cdots|dots|'
               r'equiv|sim|rightarrow|leftarrow|lbrace|rbrace|langle|rangle|Delta|nabla|mathrm|text|operatorname|ell)\b', ' ', s)
    # ℓ y similares no se usan; `\ell` ya se ha quitado arriba con los operadores (se vuelve a poner si hace falta)
    out = []
    pos = 0
    n = len(s)
    while pos < n:
        c = s[pos]
        base = None
        if c == '_':           # subíndice de un paréntesis o llave: no es un símbolo
            m = re.match(r'_\s*(\{(?:[^{}]|\{[^{}]*\})*\}|.)', s[pos:])
            pos += m.end() if m else 1
            continue
        if c == '\\':
            m = re.match(r'\\([A-Za-z]+)', s[pos:])
            if m:
                nombre = m.group(1)
                if nombre in GRIEGAS:
                    base = '\\' + nombre
                    pos += m.end()
                elif nombre in TRANSPARENTES:
                    pos += m.end()
                    continue
                else:
                    pos += m.end()
                    continue
            else:
                pos += 2
                continue
        elif c == 'Δ':
            m = re.match(r'Δ(\\[A-Za-z]+|[A-Za-z])', s[pos:])
            if not m:
                pos += 1
                continue
            base = 'Δ' + m.group(1)
            pos += m.end()
        elif c.isalpha() and c.isascii():
            # cifras pegadas («10^{-3}») no cuentan; una letra suelta es un símbolo
            base = c
            pos += 1
        else:
            pos += 1
            continue
        if base is None:
            continue
        # derivadas/diferenciales: «dQ», «dT/dt», «dx» (d seguida de letra) no es el símbolo d
        if base == 'd' and pos < n and (s[pos].isalpha() or s[pos] == '\\') and (not out or True):
            prev = s[pos - 2] if pos >= 2 else ' '
            if not prev.isalpha():
                continue
        sub = ''
        m = re.match(r'\s*_\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\\[A-Za-z]+\{[^{}]*\}|\\[A-Za-z]+|.)', s[pos:])
        if m:
            sub = _sub_norm(m.group(1))
            pos += m.end()
        m2 = re.match(r'\s*\^\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\\[A-Za-z]+|.)', s[pos:])
        if m2:
            pos += m2.end()
        # `_` + `^` en cualquier orden
        if not sub:
            m = re.match(r'\s*_\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\\[A-Za-z]+\{[^{}]*\}|\\[A-Za-z]+|.)', s[pos:])
            if m:
                sub = _sub_norm(m.group(1))
                pos += m.end()
        out.append(base + ('_' + sub if sub else ''))
    vistos, res = set(), []
    for x in out:
        if x not in vistos:
            vistos.add(x)
            res.append(x)
    return res


def cargar_glosario():
    glos = {'comun': json.loads(GLOSARIO.read_text(encoding='utf8')) if GLOSARIO.exists() else {}}
    for f in sorted(CONTENIDO.glob('tema_*/simbolos.json')):
        glos[str(int(f.parent.name.split('_')[1]))] = json.loads(f.read_text(encoding='utf8'))
    return glos


def sub_generico(sub, glos, tema):
    """Significado de un subíndice de estado o proceso (`a`, `ab`, `12`, `A`, `1`) o de uno del glosario (`Cu`, `final`)."""
    subs = {**glos.get('comun', {}).get('subs', {}), **glos.get(str(tema), {}).get('subs', {})}
    if sub in subs:
        return subs[sub]
    if re.fullmatch(r'[a-dA-D]{2,3}', sub):
        return 'en el proceso ' + '→'.join(sub.lower() if sub.islower() else sub)
    if re.fullmatch(r'[a-dA-D]', sub):
        return f'en el estado {sub}'
    if re.fullmatch(r'[1-4]{2}', sub):
        return f'en el proceso {sub[0]}→{sub[1]}'
    if re.fullmatch(r'[1-4]', sub):
        return f'en el estado {sub}'
    return None


def significado(simbolo, tema, glos, presentes, locales):
    """Definición de `simbolo` o None."""
    if simbolo in locales:
        return locales[simbolo]
    for ambito in (str(tema), 'comun'):
        v = glos.get(ambito, {}).get(simbolo)
        if v is None:
            continue
        if isinstance(v, str):
            return v
        for alt in v:
            if all(x in presentes for x in alt.get('si', [])) and not any(x in presentes for x in alt.get('no', [])):
                return alt['def']
    # variación: ΔX = «variación de» + significado de X
    if simbolo.startswith('Δ'):
        b = significado(simbolo[1:], tema, glos, presentes, locales)
        if b:
            return 'variación de ' + (b[0].lower() + b[1:] if not b.startswith(('E_', 'T_')) else b)
    # símbolo con subíndice: base + significado del subíndice
    if '_' in simbolo:
        base, sub = simbolo.split('_', 1)
        g = sub_generico(sub, glos, tema)
        if g:
            b = significado(base, tema, glos, presentes, locales)
            if b:
                return f'{b} {g}'
    return None


def latex_simbolo(s):
    s = s.replace('→', '\\to ')
    if s.startswith('Δ'):
        return '\\Delta ' + latex_simbolo(s[1:])
    if '_' in s:
        b, sub = s.split('_', 1)
        if sub in ('parallel', 'perp'):
            return f'{b}_{{\\{sub}}}'
        if re.fullmatch(r'[0-9]|[A-Za-z]', sub) or True:
            return f'{b}_{{{sub}}}' if not re.fullmatch(r'[A-Za-zñáéíóú]{2,}', sub) else f'{b}_\\text{{{sub}}}'
    return s


def linea_donde(simbs, tema, glos, presentes, locales, etiqueta='Donde'):
    faltan, partes = [], []
    for s in simbs:
        d = significado(s, tema, glos, presentes, locales)
        if d is None:
            faltan.append(s)
        else:
            partes.append(f'${latex_simbolo(s)}$ {d}')
    return (f'<p class="donde"><b>{etiqueta}:</b> ' + '; '.join(partes) + '.</p>') if partes else '', faltan


def locales_de(html):
    return {m.group(1).strip(): m.group(2).strip() for m in re.finditer(r'<!--def:\s*([^=]+?)\s*=\s*(.+?)-->', html)}


DONDE_RE = re.compile(r'\n?[ \t]*<p class="donde">.*?</p>', re.S)


def simbolos_unidad(html, solo_formulas=False):
    """Símbolos de las fórmulas de una unidad; `presentes` = todos los de la unidad."""
    trozos = segmentos_math(re.sub(r'<!--.*?-->', '', DONDE_RE.sub('', html), flags=re.S))   # los comentarios de definición no son fórmulas
    todos = []
    for _, m in trozos:
        todos += simbolos_de(m)
    elegidos = []
    for tipo, m in trozos:
        if solo_formulas and tipo != 'd' and '=' not in m:     # en la prosa solo cuentan las fórmulas, no las letras mencionadas
            continue
        elegidos += simbolos_de(m)
    ordenados = []
    for x in elegidos:
        if x not in ordenados:
            ordenados.append(x)
    return ordenados, set(todos)


def procesar_html_caja(html, tema, glos):
    """Devuelve (html nuevo, faltan). Solo toca cajas con fórmula en display."""
    sin = DONDE_RE.sub('', html)
    # se definen todos los símbolos de la caja: fórmulas, ejemplos y errores típicos
    simbs, presentes = simbolos_unidad(sin)
    loc = locales_de(html)
    linea, faltan = linea_donde(simbs, tema, glos, presentes, loc)
    if not linea:
        return sin, faltan
    ultimo = list(re.finditer(r'\$\$.+?\$\$', sin, re.S))
    pos = ultimo[-1].end() if ultimo else len(sin.rstrip())
    return sin[:pos] + '\n' + linea + sin[pos:], faltan


def procesar_ejercicio(html, tema, glos):
    sin = DONDE_RE.sub('', html)
    m = re.search(r'(<div class="box thm formulas">.*?)(</div>)', sin, re.S)
    if not m:
        return html, []
    simbs, presentes = simbolos_unidad(re.sub(r'<div class="recipe">.*?</div>', '', sin, flags=re.S))
    loc = locales_de(html)
    linea, faltan = linea_donde(simbs, tema, glos, presentes, loc)
    if not linea:
        return sin, faltan
    return sin[:m.end(1)] + '    ' + linea + sin[m.end(1):], faltan


def procesar_tabla(html, tema, glos, etiqueta='Símbolos'):
    sin = DONDE_RE.sub('', html)
    simbs, presentes = simbolos_unidad(sin)
    loc = locales_de(html)
    linea, faltan = linea_donde(simbs, tema, glos, presentes, loc, etiqueta)
    if not linea:
        return sin, faltan
    return sin.rstrip('\n') + '\n' + linea + '\n', faltan


def trabajar(n, glos, escribir=True):
    """Procesa el tema n. Devuelve ({unidad: [símbolos sin definir]}, [ficheros que cambiarían])."""
    d = CONTENIDO / f'tema_{n:02d}'
    faltan, cambian = {}, []
    tj = d / 'tema.json'
    t = json.loads(tj.read_text(encoding='utf8'))
    mod = False
    for i, b in enumerate(t['bloques']):
        if b.get('t') == 'caja' and b.get('k') in ('def', 'thm', 'intu', 'tip', 'warn', 'ex') and isinstance(b.get('html'), (str, list)):
            if isinstance(b['html'], list):          # `html` como lista de líneas: se unen igual que hace tema_datos
                b['html'] = '\n'.join(b['html'])
                mod = True
            nuevo, f = procesar_html_caja(b['html'], n, glos)
            if f:
                faltan[f'tema.json caja {i} «{b.get("h", "")[:40]}»'] = f
            if nuevo != b['html']:
                b['html'] = nuevo
                mod = True
    if mod:
        cambian.append(tj)
        if escribir:
            tj.write_text(json.dumps(t, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    for f in sorted((d / 'ejercicios').glob('*.html')):
        txt = f.read_text(encoding='utf8')
        nuevo, fl = procesar_ejercicio(txt, n, glos)
        if fl:
            faltan[f'ejercicios/{f.name}'] = fl
        if nuevo != txt:
            cambian.append(f)
            if escribir:
                f.write_text(nuevo, encoding='utf8')
    for nombre in ('en5.html', 'chuleta-tabla.html'):
        f = d / 'partes' / nombre
        if not f.exists():
            continue
        txt = f.read_text(encoding='utf8')
        if nombre == 'en5.html':
            m = re.search(r'(<h3>Las 6 [^<]*(?:fórmulas|reglas)[^<]*</h3>\s*<table>.*?</table>)(.*?)(<h3>Qué cae en examen</h3>)', txt, re.S)
            if not m:
                continue
            tabla, medio = m.group(1), m.group(2)
            nueva, fl = procesar_tabla(tabla, n, glos)
            nuevo = txt.replace(m.group(0), nueva.rstrip('\n') + '\n\n' + m.group(3))
        else:
            nuevo, fl = procesar_tabla(txt, n, glos)
        if fl:
            faltan[f'partes/{nombre}'] = fl
        if nuevo != txt:
            cambian.append(f)
            if escribir:
                f.write_text(nuevo, encoding='utf8')
    return faltan, cambian


def main(argv):
    comprobar = '--comprobar' in argv
    temas = [int(a) for a in argv if a.isdigit()]
    glos = cargar_glosario()
    if not temas:
        temas = sorted(int(k) for k in glos if k.isdigit())
    glos.setdefault('comun', {})
    codigo = 0
    for n in temas:
        faltan, cambian = trabajar(n, glos, escribir=not comprobar)
        for u, s in faltan.items():
            print(f'T{n} {u}: sin definir {", ".join(s)}')
            codigo = 1
        if comprobar and cambian:
            print(f'T{n}: {len(cambian)} ficheros con «Donde» desactualizado')
            codigo = 1
        elif cambian:
            print(f'T{n}: actualizados {len(cambian)} ficheros')
    return codigo


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
