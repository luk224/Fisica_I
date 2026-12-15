/* Flashcards imprimibles: monta hojas A4 (2×4 tarjetas de 100×70 mm) desde el JSON incrustado en la página.
   Modos: «doble» (hoja de preguntas y, detrás, hoja de respuestas con las columnas invertidas: voltear por el lado largo)
          «plegar» (4 tiras por hoja: pregunta | respuesta, se corta y se dobla por la mitad). */
(function () {
  'use strict';
  var datos = JSON.parse(document.getElementById('fc-datos').textContent);
  var TIPOS = { formula: 'Fórmula', concepto: 'Concepto', metodo: 'Método', teoria: 'Teoría', cuestion: 'Cuestión', error: 'Error típico', ejemplo: 'Ejemplo' };
  var MODULOS = { 1: [1, 5], 2: [6, 11], 3: [12, 16], 4: [17, 20] };
  var el = {};
  ['prio', 'modulo', 'modo', 'orden', 'cuenta', 'hojas', 'imprimir'].forEach(function (i) { el[i] = document.getElementById('fc-' + i); });
  var tiposSel = Array.prototype.slice.call(document.querySelectorAll('#fc-tipos input'));
  var semilla = 1;

  function guardar() {
    try { localStorage.setItem('fc-ajustes', JSON.stringify({ prio: el.prio.value, modulo: el.modulo.value, modo: el.modo.value, orden: el.orden.value, tipos: tiposSel.filter(function (c) { return !c.checked; }).map(function (c) { return c.value; }) })); } catch (e) {}
  }
  function cargar() {
    try {
      var a = JSON.parse(localStorage.getItem('fc-ajustes') || 'null');
      if (!a) return;
      ['prio', 'modulo', 'modo', 'orden'].forEach(function (k) { if (a[k]) el[k].value = a[k]; });
      tiposSel.forEach(function (c) { c.checked = (a.tipos || []).indexOf(c.value) < 0; });
    } catch (e) {}
  }
  function alea() { semilla = (semilla * 16807) % 2147483647; return semilla / 2147483647; }

  function seleccion() {
    var pmax = +el.prio.value, mod = el.modulo.value, ok = tiposSel.filter(function (c) { return c.checked; }).map(function (c) { return c.value; });
    var l = datos.filter(function (c) {
      if (c.p > pmax || ok.indexOf(c.tipo) < 0) return false;
      if (mod !== '0') { var r = MODULOS[mod]; if (c.t < r[0] || c.t > r[1]) return false; }
      return true;
    });
    if (el.orden.value === 'azar') {
      semilla = 7; for (var i = l.length - 1; i > 0; i--) { var j = Math.floor(alea() * (i + 1)); var x = l[i]; l[i] = l[j]; l[j] = x; }
    } else {
      l = l.map(function (c, i) { return [c, i]; }).sort(function (a, b) { return a[0].t - b[0].t || a[0].p - b[0].p || a[1] - b[1]; }).map(function (x) { return x[0]; });
    }
    return l;
  }

  function cara(c, lado, n) {
    var d = document.createElement('div');
    d.className = 'tarjeta ' + (lado === 'q' ? 'pregunta' : 'respuesta') + ' p' + c.p;
    var cab = '<div class="cab"><span>Tema ' + c.t + ' · ' + (TIPOS[c.tipo] || c.tipo) + '</span><span class="pr" title="Prioridad ' + c.p + '">' + '●'.repeat(4 - c.p) + '</span></div>';
    var cuerpo = '<div class="cuerpo"><div class="txt">' + (lado === 'q' ? c.q : c.a) + '</div></div>';
    var pie = '<div class="pie"><span>' + (lado === 'q' ? 'Pregunta' : 'Respuesta') + '</span><span>' + (lado === 'a' && c.ref ? c.ref : '') + '</span><span>' + n + '</span></div>';
    d.innerHTML = cab + cuerpo + pie;
    return d;
  }
  function hoja(clase) { var h = document.createElement('section'); h.className = 'hoja ' + clase; return h; }

  function montar() {
    var l = seleccion(), cont = el.hojas;
    cont.innerHTML = '';
    var modo = el.modo.value, porHoja = modo === 'doble' ? 8 : 4, i, k;
    for (i = 0; i < l.length; i += porHoja) {
      var grupo = l.slice(i, i + porHoja);
      if (modo === 'doble') {
        var f = hoja('frente'), b = hoja('dorso');
        grupo.forEach(function (c, j) { f.appendChild(cara(c, 'q', i + j + 1)); });
        for (k = 0; k < grupo.length; k += 2) {            /* dorso: columnas intercambiadas en cada fila */
          if (grupo[k + 1]) b.appendChild(cara(grupo[k + 1], 'a', i + k + 2));
          else { var v = document.createElement('div'); v.className = 'tarjeta vacia'; b.appendChild(v); }
          b.appendChild(cara(grupo[k], 'a', i + k + 1));
        }
        cont.appendChild(f); cont.appendChild(b);
      } else {
        var h = hoja('tiras');
        grupo.forEach(function (c, j) { h.appendChild(cara(c, 'q', i + j + 1)); h.appendChild(cara(c, 'a', i + j + 1)); });
        cont.appendChild(h);
      }
    }
    el.cuenta.textContent = l.length + ' tarjetas · ' + cont.children.length + ' hojas A4' + (modo === 'doble' ? ' (' + cont.children.length / 2 + ' hojas impresas a doble cara)' : '');
    if (window.renderMathInElement) renderMathInElement(cont, { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }], throwOnError: false });
    ajustar();
  }

  /* Reduce la letra de cada tarjeta hasta que el texto cabe. */
  function ajustar() {
    var go = function () {
      document.querySelectorAll('.tarjeta .cuerpo').forEach(function (c) {
        var t = c.firstChild, s = 19;
        t.style.fontSize = s + 'px';
        while (s > 5.5 && (t.scrollHeight > c.clientHeight + 1 || t.scrollWidth > c.clientWidth + 1)) { s -= 0.5; t.style.fontSize = s + 'px'; }
        if (s < 6.5) c.parentNode.classList.add('apretada');
      });
    };
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(go); else go();
  }

  cargar();
  try { var q = new URLSearchParams(location.search); ['prio', 'modulo', 'modo', 'orden'].forEach(function (k) { if (q.get(k)) el[k].value = q.get(k); }); } catch (e) {}
  [el.prio, el.modulo, el.modo, el.orden].concat(tiposSel).forEach(function (x) { x.addEventListener('change', function () { guardar(); montar(); }); });
  el.imprimir.addEventListener('click', function () { window.print(); });
  window.addEventListener('beforeprint', ajustar);
  if (document.readyState === 'complete') montar(); else window.addEventListener('load', montar);
})();
