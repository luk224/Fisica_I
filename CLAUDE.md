# CLAUDE.md — Física I (UNED, Grado en Ingeniería, curso 2026-27)

**Objetivo del proyecto:** que el usuario apruebe la asignatura y sepa resolver los problemas que caen en examen.
**Producto principal:** un resumen HTML por cada **tema** dentro de su **bloque** (`temas/tema_NN_slug.html`), pensado para alguien que lo estudia **por primera vez**, con ejercicios resueltos (del libro y, siempre que exista, de examen real) y **la fuente (libro + página) visible en lateral o al pasar el ratón**.

Idioma: **español** (todo el contenido, comentarios y comunicación con el usuario). El libro de ejercicios (E) está en inglés: traducir al redactar, no copiar literal.

Esta asignatura **no tiene subtemas**, sino **bloques que agrupan temas completos** (p. ej. Bloque Mecánica → Tema 11 Equilibrio y Elasticidad). Un HTML = un tema completo (no una subsección).

## 1. Fuentes (carpeta padre `E:\UNED\FISICA I\`)

| Clave | Fuente | Archivo original | Texto extraído (`fuentes_txt/`) | Uso |
|---|---|---|---|---|
| **U** | *Sears & Zemansky, Física Universitaria con Física Moderna* (vol. 1, 14ª ed., Young & Freedman). **Libro oficial** de la bibliografía básica de la guía docente | `Fisica_universitara_con_fisica_moderna_I.pdf` | `sears.txt` | Estructura, definiciones, notación, figuras y enunciados de referencia. **Manda el temario.** |
| **E** | *Instructor's Solutions Manual*, University Physics 14th ed. (mismo autor, en **inglés**) | `INSTRUCTORS_SOLUTIONS_MANUAL_14TH_EDITIO 2.pdf` | `solman.txt` | Desarrollo paso a paso de los problemas de fin de capítulo de U (mismo número de problema, p. ej. «1.45»). Traducir y ampliar pasos al redactar, no copiar literal. |
| **X** | Exámenes reales de convocatorias pasadas (2018-2025) | `Examanes/*.pdf` (14 individuales + 2 recopilatorios) | `fuentes_txt/examenes/*.txt` + índice `fuentes_txt/examenes_por_tema.md` | Ejercicios de examen reales citables por tema — **usar siempre que exista uno para el tema que se redacta.** |
| Guía | Guía docente oficial, asignatura 68901016, curso 2026/27 | `Guia.pdf` | `fuentes_txt/guia.txt` | Cronograma (lista de 20 temas), sistema de evaluación, bibliografía. Fuente de verdad del temario; no inventar nada que no esté aquí. |

Los `.txt` se generan con `pdftotext -layout -enc UTF-8` (páginas separadas por `\f`). Si `pdftotext` de Git Bash falla por tildes/espacios en el nombre, copiar antes el PDF a un nombre ASCII y extraer desde ahí.

### Numeración de páginas (citar SIEMPRE la página **impresa** cuando exista)
- **U**: página impresa = página PDF **− 28**. Offset verificado de forma independiente en 8 puntos a lo largo de todo el volumen (cabeceras de sección, p. ej. «1.10 Productos de vectores 23» en PDF 51 → 51−28=23; «12.2 Presión en un fluido 373» en PDF 401 → 401−28=373; «20.8 Interpretación microscópica de la entropía 673» en PDF 701 → 701−28=673). Es constante en todo el libro (no cambia por capítulo).
- **E (solman)**: no tiene página de libro U. Usa su propia paginación por capítulo, formato «**cap-página**» impreso en la cabecera de cada página (p. ej. «Units, Physical Quantities, and Vectors 1-5», «Motion Along a Straight Line 2-13»). Citar tal cual (p. ej. «Solucionario 1-5») **más el número de problema** (idéntico al de U, p. ej. Problema 1.45).
- **X**: no hay página; citar como «Examen «convocatoria» P-N» usando exactamente la convocatoria y el número de pregunta tal como aparecen en `fuentes_txt/examenes_por_tema.md` (p. ej. «Examen Febrero 2025 (1ª semana) P-1»).
- El offset de U está comprobado hasta la página impresa 673 (fin del cap. 20); no hace falta ni se debe extrapolar más allá del temario de la asignatura.

## 2. Temario y cronograma (curso 2026-27)

La guía docente (`fuentes_txt/guia.txt`) da una lista plana de **20 temas**, sin agruparlos en bloques ni dar fechas por módulo (las fechas de PEC que aparecen en el PDF, «01/11», «01/12», «15/12», «10/01», son un resto de una guía de curso anterior sin actualizar — **no fiables como fecha real**, avisar al usuario de que las fechas de PEC las publica AGORA). La agrupación en **3 bloques** de abajo no es una invención: es la propia estructura en partes del libro U (Sears/Zemansky Vol. 1: Parte 1 Mecánica caps. 1-13, Parte 2 Ondas/Acústica caps. 14-16, Parte 3 Termodinámica caps. 17-20).

| Bloque | Tema | Título (guía docente) | U — página impresa de inicio (offset −28, verificado) |
|---|---|---|---|
| **Mecánica** | 1 | Unidades, cantidades físicas y vectores | p. 2 |
| | 2 | Movimiento rectilíneo | p. 36 |
| | 3 | Movimiento en dos o en tres dimensiones | p. 68 |
| | 4 | Leyes del movimiento de Newton *(en U: «Leyes de Newton del movimiento»)* | p. 102 |
| | 5 | Aplicación de las leyes de Newton | p. 130 |
| | 6 | Trabajo y energía cinética | p. 172 |
| | 7 | Energía potencial y conservación de la energía mecánica | p. 204 |
| | 8 | Cantidad de movimiento, impulso y colisiones | p. 238 |
| | 9 | Rotación de cuerpos rígidos | p. 274 |
| | 10 | Dinámica del movimiento de rotación | p. 304 |
| | 11 | Equilibrio y elasticidad | p. 340 |
| | 12 | Mecánica de fluidos | p. 370 |
| | 13 | Gravitación | p. 400 |
| **Oscilaciones y ondas** | 14 | Movimiento periódico | p. 434 |
| | 15 | Ondas mecánicas | p. 470 |
| | 16 | Sonido y oído | p. 506 |
| **Termodinámica** | 17 | Temperatura y calor | p. 546 |
| | 18 | Propiedades térmicas de la materia | p. 584 |
| | 19 | Primera ley de la termodinámica | p. 618 |
| | 20 | Segunda ley de la termodinámica | p. 647 |

Las páginas de inicio son un ancla aproximada (primer párrafo detectado del capítulo, puede estar 1-2 páginas dentro de la portadilla del capítulo): al redactar, confirmar el rango exacto de páginas de cada tema en `fuentes_txt/sears.txt` antes de citarlo.

### Módulos y fechas de PEC (publicadas en AGORA; `index.html` agrupa por estos 4 módulos)
| Módulo | Temas | PEC (cuestionario) | Abre | Cierra |
|---|---|---|---|---|
| 1 | 1-5 | PEC 1 | vie 30-oct-2026 00:00 | lun 2-nov-2026 23:59 |
| 2 | 6-11 | PEC 2 | vie 27-nov-2026 00:00 | lun 30-nov-2026 23:59 |
| 3 | 12-16 | PEC 3 | vie 11-dic-2026 00:00 | lun 14-dic-2026 23:59 |
| 4 | 17-20 | PEC 4 | vie 15-ene-2027 00:00 | lun 18-ene-2027 23:59 |

(Estas fechas, dadas por el usuario, sustituyen a las de la guía PDF; la agrupación en 3 partes del libro U de arriba es solo la del libro.)

### Sistema de evaluación (guía docente, íntegro)
- **Examen presencial** (80% de la nota): 2 problemas (3 puntos cada uno) + 1 pregunta de teoría a elegir entre 2 opciones (4 puntos, incluye 2 cuestiones cortas relacionadas). Duración 120 min. Solo calculadora no programable. Nota mínima 5 para aprobar sin PEC (máximo 9,5 sin PEC); nota mínima 4 para que sumen las PEC.
- **PEC** (15%, voluntarias): 4 pruebas de evaluación continua a través de AGORA. Renunciar a ellas no penaliza (la nota final sería solo examen+prácticas).
- **Prácticas de laboratorio** (5%, **obligatorias**, imprescindibles para aprobar; válidas 5 cursos si ya superadas).
- Fórmula: con PEC, `CFA = 0,8·CPP + 0,15·CPEC + 0,05·CLAB`; sin PEC, `CFA = 0,95·CPP + 0,05·CLAB`. Se toma la mayor de las dos.

### Bibliografía (guía docente)
- **Básica**: Young & Freedman, *Sears-Zemansky Física Universitaria* (vol. 1), Pearson Addison-Wesley — es la fuente U de este proyecto.
- **Complementaria**: Lorente Guarch / Rueda de Andrés, *Física* (2 vols.), UNED; *La física en problemas*, Tébar Flores (no localizado un PDF de ninguno de los dos en `E:\UNED\FISICA I\`; si aparece, añadir como fuente nueva y actualizar esta tabla).

### Unidades de resumen
Un HTML por tema completo: `tema_01_unidades_vectores.html` … `tema_20_segunda_ley_termodinamica.html`. Orden de trabajo = orden del temario (o el que pida el usuario; puede pedir saltarse temas que no entren en su examen).

## 3. Formato de los resúmenes HTML

Ficheros y estructura:
```
E:\UNED\FISICA I\Claude\
  CLAUDE.md
  index.html                      índice por bloques (actualizarlo al terminar cada tema)
  assets/resumen.css, resumen.js  estilo y comportamiento COMPARTIDOS (no duplicar en cada tema)
  assets/katex/                   KaTeX local (offline)
  contenido/plantilla_tema/        esqueleto (tema.json + ejemplos) que se copia a contenido/tema_NN/
  temas/tema_NN_slug.html          …
  fuentes_txt/                    texto de los PDF + índice de exámenes
  herramientas/extraer_figura.py   recorta figuras del libro U
  herramientas/figuras_svg.py      librería para generar las figuras SVG propias
  assets/three/, interactivos.js|css, escenas/  motor three.js r147 local (2D ortográfico y 3D) y una escena por interactivo
  herramientas/capturar_interactivos.py  captura PNG estática de cada interactivo (PDF y sin WebGL)
  simulaciones/                   simulaciones interactivas (sim_tema03.html…); acceso solo desde el botón de la tarjeta en index.html
  contenido/tema_NN/              FUENTE de los temas migrados (los 20 temas, todos en formato estudio): tema.json + ejercicios/ + partes/ (ver §8). Las páginas de temas/ se generan desde aquí
  assets/figs/tNN/                figuras SVG sueltas (cargan al hacer scroll); assets/busqueda*.js buscador; assets/figuras.js, estudio.css|js
  pruebas/                        pruebas automáticas (python pruebas/ejecutar.py); .github/workflows/pruebas.yml las lanza en cada push
  cambios.html                    página de cambios generada desde git
  .claude/agents/, .claude/skills/
```

Reglas de contenido (para alguien que estudia por primera vez):
1. **Intuición primero**: cada concepto = idea en lenguaje llano + ejemplo/analogía → definición formal → ejemplo → error típico. Nada de «es evidente».
2. **Prerrequisitos** al principio y **mapa del tema** (qué se pide en los ejercicios y qué ha caído en examen).
3. Cajas: `def` (definición), `thm` (teorema/ley/propiedad), `ex` (ejemplo resuelto), `tip` (truco de examen), `warn` (error típico), `intu` (intuición).
4. **Ejercicios resueltos**: prioridad a los de **X** (examen real) del tema — ver `fuentes_txt/examenes_por_tema.md» —, resueltos paso a paso con el «por qué» de cada paso; completar con ejercicios de **E** (traducidos y ampliados, no copiados) y ejemplos propios sencillos → difíciles. Cada ejercicio enseña un **método reutilizable** (recuadro «Receta»). Si un tema no tiene ningún ejercicio de examen real disponible, decirlo y usar E/propios, sin fingir que viene de un examen.
5. Al final: **chuleta** (fórmulas/leyes clave), **lista de comprobación** («sé hacer…») y errores frecuentes.
6. Matemáticas con **KaTeX** local (`$…$`, `$$…$$`). Figuras en **SVG inline** (obligatorias, ver regla 12). Todo debe verse bien en claro/oscuro y en móvil, e imprimirse.
7. **Fuentes visibles**: cada definición, ley, ejemplo y ejercicio lleva `<span class="src" data-l data-ref>` con la clave (U/E/A/X/P) y la referencia exacta (ej. `U §11.2 p.342`, `Solucionario 1-5 Prob. 1.45`, `Examen Feb 2025 (1ª sem.) P-1`). Si es explicación propia sin fuente, `data-l="P"`.
8. Prioridad de fuentes: **U** define lo que cae en examen (notación, leyes, alcance); **X** para ejemplos de examen reales; **E** para ejercicios adicionales del libro. Si otra fuente contradice a U en notación o alcance, gana U (sin mencionar la discrepancia: regla 8 bis).
8 bis. **Sin erratas ni comparativas entre fuentes en el temario.** En los HTML no se escribe nada sobre erratas de libros, solucionarios o exámenes («errata de E», «la oficial se equivoca/omite», «E dice… pero…»), ni sobre incoherencias o diferencias de notación, definición o enfoque entre fuentes (U frente a Lay/Stewart/Larson…): nada de cajas «Erratas…», «Aviso sobre el libro», «Cómo lo cuenta Lay», «Tabla Lay ↔ U», ni apartados «Erratas y avisos», ni frases sueltas del tipo «X escribe… debe ser…». Si una fuente falla o difiere de U, se escribe directamente lo correcto (manda U) y no se menciona. Una explicación alternativa de otro libro se integra como explicación normal, sin contrastarla con U. El generador de PDF filtra además los restos que pudieran quedar.
9. **Rigor**: no inventar páginas, enunciados ni convocatorias de examen. Toda cita se verifica en `fuentes_txt/`. Todo cálculo numérico se comprueba (con Python/sympy) antes de publicarlo.
10. Estilo de las cajas y componentes: ver `assets/resumen.css` y `contenido/plantilla_tema/` (no reinventar).
11. **Figuras: preferir recortes del libro U a SVG.** Si U ya tiene la figura, recórtala con `python herramientas/extraer_figura.py` (ver cabecera del script; página PDF de U = impresa + 28) y guarda en `assets/img/`. En el HTML: `<figure class="bookfig"><img src="../assets/img/nombre.png" alt="descripción" loading="lazy"><figcaption>… <span class="src" …></span></figcaption></figure>`. SVG inline para las figuras propias que no existan ya en el libro (ver regla 12). Las imágenes son solo para uso personal de estudio: no se comparten fuera de este proyecto ni se suben con las páginas indexables (ver §4b).
12. **Figuras SVG explicativas (obligatorias en todo tema nuevo).** Además de los recortes del libro, cada tema lleva figuras SVG propias que *expliquen* el concepto o el método, en dos sitios: (a) **en la teoría**, una por cada operación, ley o concepto que se entienda mejor dibujado (p. ej. suma/resta de vectores, componentes, gráficas x-t / v-t con cuerda y tangente, trayectorias con sus vectores, diagramas de cuerpo libre, pares acción-reacción, ciclos pV, ondas); (b) **en los ejercicios** (X y E) donde el dibujo ayude a plantear o interpretar el resultado (gráficas con los puntos y valores clave, esquemas del enunciado, DCL, triángulos de vectores). Se coloca la figura justo después del cuadro o de los pasos (`</ol>`) a los que ilustra. Reglas de calidad:
    - Formato: `<figure class="fig"><svg class="fig" viewBox=… role="img" aria-label=…>…</svg><figcaption>… <span class="src" data-l="P" data-ref="Diagrama propio de …">P</span></figcaption></figure>`. Son figuras propias → fuente `P`. Si el dibujo reproduce un caso del libro/examen, decirlo en `data-ref` (p. ej. «Diagrama propio del ejemplo 2.5»).
    - Generarlas con `herramientas/figuras_svg.py` (flechas con punta de tamaño fijo, ejes de datos, subíndices reales con `v_{x}`, colores solo con variables CSS `var(--acc)`, `--A`, `--X`, `--E`, `--mut`, `--fg`) para que se vean en claro y oscuro. Nada de colores fijos ni de `_` suelto en el texto SVG.
    - **Coherencia numérica:** los valores dibujados (alturas, tiempos, fuerzas, ángulos) son los del cálculo ya verificado con sympy; si una escala no es real (p. ej. peso frente a una fuerza de impacto), decirlo en el dibujo («no a escala»).
    - Etiquetas dentro del `viewBox` (sin texto recortado), sin solapes con flechas o curvas, legibles a ~330 px de ancho (móvil). **Comprobar cada figura visualmente** (navegador, claro y oscuro) antes de darla por buena.
    - No duplicar la figura del libro: si U ya trae el dibujo (recorte `bookfig`), la SVG solo se añade si aporta algo distinto (valores del ejercicio, gráfica asociada, comparación).

12 bis. **Dibujo de planteamiento en los problemas de examen (X).** Al inicio de la respuesta de cada X (justo tras el enunciado) va una figura `xN-planteamiento`: esquema del enunciado con datos e incógnitas y un DCL por cuerpo con los ejes elegidos, sin resultados numéricos, como se dibujaría en el examen. Se genera con `herramientas/planteamiento.py` (ver su cabecera); hecho en todos los problemas numéricos de examen (temas 2-3, 5-8, 10, 13-14 y 18-20; las preguntas de teoría y cuestiones no llevan dibujo).
13. **Ejemplos interactivos con three.js (2D y 3D) dentro del tema.** Motor copiado del proyecto de Cálculo (sin zoom ni desplazamiento de la vista por defecto: un 2D que lo necesite lo activa con `"zoom":true` en `data-params`; las asas siempre se arrastran y el 3D solo rota; misma API: `Interactivos.registrar(nombre, ctx => …)`, carga perezosa, claro/oscuro, zoom 2D). Se añade un `<figure class="interactivo" data-escena="…" data-params='{"dim":2}'>` tras la explicación del concepto que ilustra (3D: sin `dim`; 2D: `{"dim":2}`; `{"marcas":false}` quita los números de los ejes) cuando **mover un parámetro enseña algo que la figura estática no**: máx. 2-3 por tema, nunca sustituye a los ejercicios resueltos ni a las figuras SVG/del libro, no entra en la chuleta. Fuente `data-l="P"`. La escena va en `assets/escenas/<nombre>.js`; el `<head>` del tema lleva `interactivos.css` y `interactivos.js` (ya en los temas 1-6). Reglas: colores solo con la paleta del motor (`c.colores()`: `S`=--U, `L`=--X, `A`, `E`, `W`=--warn-b, `acc`, `fg`, `mut`, `bd`), `escalaX(k)` si los ejes tienen unidades distintas (gráficas x-t, F-x), helpers `flecha2D`, `flecha` (3D), `cinta`, `punto`, `grafica`, `ejes2D(…, sx, sy)`, `techo`, `paso`; valores mostrados calculados con las mismas fórmulas del tema y **comprobados con Python/sympy**; las flechas que no están a escala se dicen en la leyenda. **Manipulación directa (solo 2D):** además de los deslizadores, una escena puede declarar asas con `ctx.agarres([{ x(), mover(wx, wy), ver(), titulo }])` (círculos pulsantes que se arrastran sobre el dibujo; `mover` pasa el valor al deslizador con `ctx.fijar(deslizador, valor)` para que ambos vayan a la par; `ctx.slider` devuelve el `<input>`). Hechos: plano inclinado (vértice de la rampa, con ángulo crítico a trazos), flotación (cubo sostenido y sonda de presión), proyectil (flecha de v₀ y proyectil sobre la trayectoria), fuerzas (puntas de F₁ y F₂), trabajo del resorte (x₁ y x₂), Torricelli (orificio), choques (borde de cada bloque = masa), choque 2D (trayectoria = parámetro de impacto), MAS (estado inicial en el fasor), onda viajera (partícula, cresta, λ y T), órbitas (flecha de lanzamiento y nave) y ciclos pV (punto sobre la recta, B), más resorte+rampa, pozo de potencial, cable que se desenrolla, escalera, esfuerzo-deformación, procesos pV, Doppler, onda estacionaria, amortiguadas, g(r), ejes paralelos, MUA, explosión, entropía, motor Diesel, gas ideal, Maxwell, dilatación, momento angular y rodadura. Sin asas (por diseño): los 3D (vectores, péndulo cónico, dos cuerdas, precesión), Carnot (ejes normalizados), calentamiento, tubo sonoro y cinemática de rotación. Tras añadir uno: `python herramientas/capturar_interactivos.py <filtro>` (crea `assets/img/int_*.png` y la etiqueta `<img class="int-static">`). Hechos: T1 `vectores` (3D, A·B y A×B), T2 `mua` (x-t y v-t), T3 `proyectil` y `circulo`, T4 `fuerzas`, T5 `plano-inclinado` y `pendulo-conico` (3D), T6 `trabajo-resorte`, T20 `carnot`, `entropia` y `motor-diesel` (motor de 4 tiempos biela-manivela enlazado al ciclo pV; asas en el cigüeñal, la culata y el punto c). Ideas para los temas siguientes: T7 pozo de potencial y conservación de E, T8 colisiones 1D/2D con momento y K, T9-10 rotación (rodadura, torque 3D), T11 equilibrio/elasticidad, T12 presión y empuje, T13 órbitas (Kepler, 3D), T14-15 MAS y ondas (superposición), T16 batidos/Doppler, T17-20 gases (pV, ciclos).

## 4. Flujo de trabajo por tema (subagentes en `.claude/agents/`)

| Agente | Modelo | Función |
|---|---|---|
| `fuentes-fisica` | haiku | Busca en `fuentes_txt/*.txt` los pasajes de un tema en U y E, más los ejercicios de examen del tema en `fuentes_txt/examenes_por_tema.md`, y devuelve un dossier con página impresa. Solo lectura. |
| `resolutor-ejercicios` | opus | Resuelve paso a paso los ejercicios de examen (X) y del solucionario (E) asignados al tema, verifica con sympy, devuelve solución + «receta». |
| `redactor-tema` | sonnet | Escribe el HTML final a partir de la plantilla, integrando teoría, ejercicios y fuentes. |
| `revisor-tema` | opus | Revisa rigor físico, citas de página/convocatoria, cobertura del temario y de exámenes, y maquetación. Solo lectura. |

Pipeline: (1) `fuentes-fisica` → dossier del tema; (2) `resolutor-ejercicios` (puede ir en paralelo con 3 si el dossier ya está); (3) `redactor-tema`; (4) `revisor-tema`; (5) corregir, actualizar `index.html` y avisar al usuario. Al empezar un tema, la conversación principal coordina y **no** escribe el HTML a mano salvo retoques puntuales.
Skills de diseño disponibles para el redactor: `frontend-design:frontend-design`, `carattere` (tipografía), `componi` (layout), `scrutinio` (accesibilidad/rendimiento), `lucida` (pulido final). Skill propio del proyecto: `resumen-fisica` (`.claude/skills/`).

## 4b. Publicación en GitHub (obligatorio tras cada cambio)
Repositorio: `git@github.com:luk224/Fisica_I.git` (rama `main`, **público**). Web: https://luk224.github.io/Fisica_I/ (GitHub Pages desde `main`, carpeta raíz; hay `.nojekyll`).
**Cada vez que se termine un tema nuevo o se haga un cambio en el proyecto (temas, assets, CLAUDE.md, agentes, índices, index.html), y antes de dar la tarea por cerrada:**
1. Actualizar `index.html` (marcar el tema como «listo») si se añadió o terminó un tema. Si se tocó un tema, ejecutar `python herramientas/construir.py --probar` (regenera páginas, buscador y cambios, y lanza las pruebas rápidas) y solo subir si pasan (§8).
2. `git add -A`, revisar `git status` (no debe entrar nada de `.gitignore`: los `.pdf` y los textos completos con copyright de `fuentes_txt/{sears,solman}.txt` se quedan fuera; regenerarlos desde los PDF originales si hacen falta; los índices propios `examenes_por_tema.md` y `guia.txt` sí se suben).
3. `git commit` con mensaje en español que diga qué tema o cambio (p. ej. «Tema 11: equilibrio y elasticidad»), terminado con la línea de coautoría del entorno.
4. `git pull --rebase origin main` si hace falta y `git push origin main`.
5. Confirmar con `git log -1` y `git status` que quedó sincronizado, e indicar al usuario el enlace de la web.
Un commit por tema o cambio coherente; no acumular varios temas sin subir. No usar `--force`. Si el push falla (red, credenciales), avisar al usuario en lugar de dejarlo sin subir en silencio.

**Dos equipos (este PC y `wyse`, ver `~/UNED/` en wyse):** el trabajo se hace desde ambos y GitHub es la fuente de verdad. Al **empezar** una sesión: `git pull --rebase --autostash origin main`. Al **terminar cada tema** (y cada cambio coherente): commit y `git push origin main` sin esperar a que lo pida el usuario. No trabajar en el mismo repo desde los dos equipos a la vez. Lo que `.gitignore` deja fuera (PDF y textos completos de `fuentes_txt/`) existe en cada equipo por separado: si falta en uno, copiarlo del otro (`tar` sobre SSH) o regenerarlo con `pdftotext`.

## 5. Comandos útiles
- Buscar en el libro oficial: `Grep pattern=… path=fuentes_txt/sears.txt` (usar `-C` para contexto).
- Leer una página de U: `python -c "print(open('fuentes_txt/sears.txt',encoding='utf8').read().split('\f')[PDF-1])"` (PDF = impresa + 28).
- Buscar un problema en el solucionario: `Grep pattern="1\.45\." path=fuentes_txt/solman.txt`.
- Ejercicios de examen ya catalogados por tema: `fuentes_txt/examenes_por_tema.md`.
- Verificar cálculos: `python -c "import sympy…"` (instalar `sympy` si falta).
- Previsualizar: abrir el HTML en el navegador (o con Claude in Chrome y captura).

## 6. Impresión y PDF
La hoja de impresión está en `assets/resumen.css` (`@media print`: A4, blanco y negro, sin fuentes `.src` ni `details.fuera`, soluciones abiertas, saltos de página controlados). El botón «Imprimir / PDF» de la barra superior lo inyecta `assets/resumen.js`. Para generar PDF: `python herramientas/exportar_pdf.py [filtro…] [--unir todo.pdf] [--color]` (B/N en `pdf/`, color en `pdf/color/`, ignorado por git; botones «Imprimir / PDF» e «Imprimir en color»; `generar_pdfs.bat` hace ambos). Al crear componentes nuevos, añadirles `break-inside: avoid` en el bloque de impresión si no deben partirse.

## 7. Tema claro/oscuro
Por defecto **siempre claro** (el CSS ya no sigue `prefers-color-scheme`); solo es oscuro si el usuario lo eligió con el botón «Claro / oscuro» (se guarda en `localStorage` con la clave `tema`). Para evitar el parpadeo al abrir, **todo HTML lleva en el `<head>`, justo tras `<meta charset>`, el script mínimo** que lee `localStorage` y pone `data-theme` antes del primer pintado (ya lo inyecta `contenido/plantilla_pagina.html` y está en `index.html`; no quitarlo). Reglas CSS propias de un tema para el modo oscuro: usar `:root[data-theme="dark"] …`, no `@media (prefers-color-scheme:dark)`.

## 8. Contenido como datos, buscador, pruebas y cambios (tema 5 = piloto del formato «estudio»)

**Formato «estudio»** (probado en el tema 5; es el que deben seguir los temas nuevos y el que se irá aplicando a los demás): arranca con «El tema en 5 minutos» (método en 4 pasos, 6 fórmulas con cuándo se usa, qué cae, rutas de estudio) y la tabla «¿Qué tipo de problema es?»; insignias de prioridad 🔴/🟡/⚪ en apartados y ejercicios; teoría condensada (una caja por idea: ley/definición + ejemplo mínimo + un error típico); mini-tests «Comprueba» con respuesta plegada al final de cada sección; ejercicios en **Núcleo** (un método distinto cada uno, con tabla «método que te llevas»; **todos los de examen real van aquí**), **Práctica** (sin dibujo) y pregunta de teoría. Estilos en `assets/estudio.css|js`. **Fuentes ocultas por defecto:** las etiquetas U/E/X/P, la leyenda y «Fuentes de este tema» no se ven hasta pulsar «Mostrar fuentes» (botón de la barra superior, lo pone `resumen.js`; se recuerda). Se siguen escribiendo en cada párrafo como pide la regla 7. **Vistas del tema** (solo en pantalla, no al imprimir; las pone `estudio.js` sin marcar nada a mano): pestañas Todo / Teoría / Ejercicios / Examen (solo con los X del tema) y casilla «Solo lo esencial», que oculta los apartados 🟡/⚪, los ejercicios y ejemplos que no son 🔴 y, en la teoría, la pregunta previa, los «Ejemplo mínimo», los ejemplos resueltos de libro, las figuras del libro y los mini-tests (en el tema 12 quita un tercio de la teoría visible); se recuerdan por página y un enlace a algo oculto vuelve a «Todo». Para que funcionen, los apartados numerados deben llevar `id="sN"` y la insignia de prioridad en el h2, y las tarjetas de ejercicio `details.sol` con su insignia y su fuente `data-l="X"`. Los ejemplos del libro solo se conservan si enseñan un método que no cubre ningún ejercicio. **Ningún ejercicio de examen real se elimina ni se acorta** (lo vigila `test_examenes_requeridos_presentes`).

**Extras de estudio en todos los temas (D9).** Cada tema lleva: `pistas` en el json de los ejercicios de Núcleo, caja «Cómo se reparte la puntuación» al final de los problemas numéricos de examen, `partes/encuentra-error.html` (4 soluciones con un fallo típico), `partes/previa-sN.html` (una pregunta previa por sección) y `partes/respuesta-modelo.html` donde no hay desarrollo modelo de teoría. Todo número nuevo se comprueba en `pruebas/numerico/tNN.py`. **Formulario:** `temas/formulario.html` se genera con `herramientas/formulario.py` (lo llama `construir.py`) desde `partes/en5.html` (tabla «Las 6 fórmulas»), `partes/chuleta-tabla.html` y `contenido/formulario.json`; no se edita a mano. **Organización del estudio:** `temas/prioridades.html` (qué cae y cuánto cuesta, tres rutas) y `temas/ruta.html` (calendario hacia atrás hasta cada PEC según las horas semanales) los genera `herramientas/prioridades.py` (lo llama `construir.py`) desde `fuentes_txt/examenes_por_tema.md` y `contenido/prioridades.json` (dependencias, fechas de PEC y correcciones de horas); las horas son una estimación automática. **Práctica al azar:** `temas/practica.html` (lo genera `herramientas/practica.py`) reúne series de 5 problemas con datos aleatorios por tema y cuestiones tipo test por módulo; los generadores están en `assets/practica.js` (`G.<tipo>`: devuelven enunciado, resultado, solución y errores típicos con su diagnóstico) y `pruebas/test_practica.py` recalcula cada resultado en Python, exige que los errores típicos no caigan dentro de la tolerancia (2 %) de la respuesta y que cada cuestión tenga una sola opción buena. Para añadir una serie: generador en el JS, su recálculo en el test y una línea en `SERIES` de `practica.py`. El índice lleva además el bloque «Cómo se aprueba» (examen, PEC, prácticas, fórmula de la nota).

**Resolución de ejercicios (formato examen, todos los temas).** Cada ejercicio resuelto empieza con un cuadro `<div class="box thm formulas"><span class="h">Fórmulas que vamos a usar</span><ul>…</ul></div>` con todas las fórmulas que se van a usar, y después `<ol class="steps">` con un paso por cuenta: ecuación en símbolos → con números → resultado en negrita, en `$$…$$` (partir las líneas largas), y como mucho una línea de explicación `<span class="por">…</span>` («Por qué:» lo pone el CSS). Sin párrafos largos: lo que se haría en el examen, sin saltarse pasos ni cuentas. Las preguntas de teoría solo llevan el cuadro de fórmulas. Hay `herramientas`-sueltas de apoyo solo en el scratchpad; la sustitución del `<ol>` se hace sobre `contenido/tema_NN/ejercicios/*.html`. Reglas de KaTeX que rompen el render (lo vigilan `pruebas/test_contenido.py` y la comprobación en Chrome): dentro de `\text{}` **no** poner «·» (usar `\text{kg}\cdot\text{m}`) ni acentos LaTeX (`\acute`, `\tilde`, `\'`: escribir la letra con tilde); un «<» suelto se lee como etiqueta (escribir `\lt`); en Python usar heredocs o cadenas raw, no cadenas normales con `\f`, `\t`, `\b`.

**Todas las letras definidas («Donde»).** Ninguna fórmula puede aparecer sin decir qué es cada símbolo. `herramientas/donde.py` (lo llama `construir.py`; se ejecuta solo con `python herramientas/donde.py [N…]`) escribe la línea `<p class="donde">` de cada caja de teoría (def, thm, intu, tip, warn, ex: fórmulas, ejemplos y errores), de cada ejercicio y de las tablas `en5`/`chuleta-tabla`, a partir de los glosarios `contenido/simbolos_comun.json` (termodinámica) y `contenido/tema_NN/simbolos.json` (el del tema manda). Las ambigüedades se resuelven con entradas condicionales `[{"si":[…],"no":[…],"def":…}]` o con un comentario local `<!--def: \theta = …-->` dentro de la unidad (clave en LaTeX; sin `$` dentro). Al escribir contenido: unidades siempre en `\text{}`, derivadas con `\mathrm{d}`, `\Delta{\vec r}`, nada de `$` de moneda; `pruebas/test_donde.py` falla si queda un símbolo sin definir o una línea desactualizada. Al añadir o cambiar una fórmula, ejecutar el generador y **leer** la línea «Donde» resultante (los subíndices genéricos «en el estado 1» y las letras del glosario común pueden ser físicamente absurdos en el contexto).

**Contenido como datos.** Un tema migrado vive en `contenido/tema_NN/`; **se edita ahí, nunca en `temas/*.html`** (se sobrescribe). `python herramientas/tema_datos.py generar N` regenera la página, `python herramientas/construir.py` regenera todo (páginas, índice del buscador y cambios). Estructura: `tema.json` (metadatos, orden de bloques, `figuras` con su pie y fuente, `examenes_requeridos`), `ejercicios/xN.json|html` (metadatos + cuerpo; `{{fig:nombre}}` inserta una figura), `partes/*.html` (fragmentos tal cual). Para migrar otro tema ya escrito: `python herramientas/tema_datos.py migrar temas/X.html N archivo.html` y `equivale N X.html` (comprueba que la página regenerada es idéntica). Las **figuras SVG** se guardan sueltas en `assets/figs/tNN/` y la página las incrusta al acercarse con el scroll (`assets/figuras.js`; conservan los colores claro/oscuro): **hace falta servir por http** (`python herramientas/servir.py`; `exportar_pdf.py` ya lo hace solo). Abrir el HTML con doble clic deja las figuras sin cargar. `capturar_interactivos.py` también actualiza los fragmentos de `contenido/`; después, regenerar.

**Buscador global** (botón «🔍 Buscar», tecla `/` o Ctrl+K, en los temas y en el índice): `assets/busqueda.js` + índice `assets/busqueda_indice.js` generado por `herramientas/construir_busqueda.py` (apartados, cajas de teoría, fórmulas y ejercicios de los 20 temas; funciona también desde `file://`). Hay que regenerarlo tras tocar un tema (lo hace `construir.py`; `test_busqueda` falla si está desactualizado).

**Pruebas** (`python pruebas/ejecutar.py --rapido`, segundos; sin `--rapido` añade Chrome sin interfaz: fórmulas KaTeX sin errores, figuras que cargan, buscador; `PRUEBAS_TODAS=1` revisa los 20 temas): integridad de `contenido/` (referencias, huérfanos, exámenes requeridos presentes y catalogados, página no retocada a mano), estructura y escapes de HTML (un `<` suelto en una fórmula se lee como etiqueta: escribir `\lt`), ids y enlaces, citas (páginas de U dentro del capítulo que la cita indica; exámenes que existen en `examenes_por_tema.md`), regla 8 bis, y **resultados numéricos recalculados con sympy** en `pruebas/numerico/tNN.py` (al migrar o escribir un tema, añadir su fichero con los resultados de cada ejercicio). GitHub Actions las ejecuta en cada push (no bloquea Pages: revisar el resultado). Capítulo 20 de U: llega hasta la p. 682 con sus problemas.

**Página de cambios:** `cambios.html` (generada desde `git log` por `herramientas/generar_cambios.py`, enlazada desde el pie del índice). Los mensajes de commit son lo que se lee ahí: claros y en español.

**Siguientes pasos:** ver `PLAN.md` (lista ordenada y retomable; marcar cada paso al terminarlo).

## Volver al índice
El enlace «← Índice de temas» (`a[href$="index.html"]`) guarda en `sessionStorage` (`volverA`) la ruta del tema (lo hace `assets/resumen.js`) y un script al final de `index.html` hace scroll hasta esa tarjeta y la resalta 2 s. No quitar ninguno de los dos; todo tema nuevo debe usar ese enlace con `href` acabado en `index.html`.
