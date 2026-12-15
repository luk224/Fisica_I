/* Estudio de flashcards una a una (móvil, tablet, PC). Datos: JSON incrustado (#fc-datos). Progreso en localStorage (clave fc-prog). */
(function () {
  'use strict';
  var datos = JSON.parse(document.getElementById('fc-datos').textContent);
  var TIPOS = { formula: 'Fórmula', concepto: 'Concepto', metodo: 'Método', teoria: 'Teoría', cuestion: 'Cuestión', error: 'Error típico', ejemplo: 'Ejemplo' };
  var $ = function (i) { return document.getElementById(i); };
  var ajustes = { modo: 'azar', prio: '2', tema: '0', estado: 'todas', sentido: 'qa', tam: 1 };
  var prog = {}, cola = [], i = 0, vuelta = false, hechas = 0, sabidas = 0, falladas = 0, inicial = 0;

  function id(c) { var h = 0, s = c.t + '|' + c.q; for (var k = 0; k < s.length; k++) h = (h * 31 + s.charCodeAt(k)) | 0; return String(h); }
  datos.forEach(function (c) { c.id = id(c); });
  function leer(k, d) { try { return JSON.parse(localStorage.getItem(k) || 'null') || d; } catch (e) { return d; } }
  function guardar() { try { localStorage.setItem('fc-prog', JSON.stringify(prog)); localStorage.setItem('fc-aj', JSON.stringify(ajustes)); } catch (e) {} }
  prog = leer('fc-prog', {});
  var a0 = leer('fc-aj', {}); for (var k0 in a0) if (k0 in ajustes) ajustes[k0] = a0[k0];

  function estado(c) { var p = prog[c.id]; return p ? p : { s: 0, f: 0, v: 0 }; }
  function dominada(c) { return estado(c).s >= 2; }

  function barajar(l) { for (var j = l.length - 1; j > 0; j--) { var r = Math.floor(Math.random() * (j + 1)), x = l[j]; l[j] = l[r]; l[r] = x; } return l; }

  function construir() {
    var l = datos.filter(function (c) {
      if (c.p > +ajustes.prio) return false;
      if (ajustes.tema !== '0') {
        if (ajustes.tema[0] === 'm') { var r = { m1: [1, 5], m2: [6, 11], m3: [12, 16], m4: [17, 20] }[ajustes.tema]; if (c.t < r[0] || c.t > r[1]) return false; }
        else if (c.t !== +ajustes.tema) return false;
      }
      var e = estado(c);
      if (ajustes.estado === 'pend' && dominada(c)) return false;
      if (ajustes.estado === 'falladas' && !(e.f > 0 && !dominada(c))) return false;
      return true;
    });
    if (ajustes.modo === 'azar') barajar(l);
    else if (ajustes.modo === 'prio') { barajar(l); l.sort(function (a, b) { return a.p - b.p; }); }
    else if (ajustes.modo === 'tema') l.sort(function (a, b) { return a.t - b.t || a.p - b.p; });
    else if (ajustes.modo === 'dificiles') { barajar(l); l.sort(function (a, b) { var ea = estado(a), eb = estado(b); return (eb.f - eb.s) - (ea.f - ea.s) || a.p - b.p; }); }
    cola = l; i = 0; vuelta = false; hechas = 0; sabidas = 0; falladas = 0; inicial = l.length;
    pintar();
  }

  function cara(c, lado) {
    var inv = ajustes.sentido === 'aq';
    var esQ = (lado === 'q') !== inv;
    return '<div class="fa-txt">' + (esQ ? c.q : c.a) + '</div>';
  }

  function pintar() {
    var cont = $('fa-card'), fin = $('fa-fin');
    $('fa-stats').textContent = 'Sabidas ' + sabidas + ' · A repasar ' + falladas + ' · Quedan ' + Math.max(0, cola.length - i);
    $('fa-barra').style.width = (inicial ? Math.min(100, hechas / (hechas + Math.max(0, cola.length - i)) * 100) : 0) + '%';
    if (!cola.length || i >= cola.length) {
      cont.hidden = true; $('fa-botones').hidden = true; fin.hidden = false;
      fin.querySelector('p').innerHTML = cola.length ? '¡Serie terminada! <b>' + sabidas + '</b> sabidas, <b>' + falladas + '</b> marcadas para repasar.' : 'No hay tarjetas con estos filtros.';
      $('fa-repetir').hidden = !falladas;
      return;
    }
    cont.hidden = false; $('fa-botones').hidden = false; fin.hidden = true;
    var c = cola[i], e = estado(c);
    cont.className = 'fa-card p' + c.p + (c.calc ? ' calc' : '') + (vuelta ? ' vuelta' : '');
    cont.innerHTML = '<div class="fa-cab"><span>Tema ' + c.t + ' · ' + (TIPOS[c.tipo] || c.tipo) + '</span><span title="Prioridad ' + c.p + '">' + '●'.repeat(4 - c.p) + '</span></div>'
      + '<div class="fa-cuerpo">' + cara(c, vuelta ? 'a' : 'q') + '</div>'
      + '<div class="fa-pie"><span>' + ((ajustes.sentido === 'aq') === vuelta ? 'Pregunta' : 'Respuesta') + '</span><span>' + (vuelta && c.ref ? c.ref : (e.v ? 'vista ' + e.v + '×' : 'nueva')) + '</span></div>';
    cont.style.setProperty('--tam', ajustes.tam);
    if (window.renderMathInElement) renderMathInElement(cont, { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }], throwOnError: false });
    $('fa-no').hidden = $('fa-si').hidden = !vuelta;
    $('fa-girar').textContent = vuelta ? '↺ Ver pregunta' : 'Ver respuesta';
  }

  var girando = false;
  function girar() {
    if (!cola.length || i >= cola.length || girando) return;
    var el = $('fa-card'), P = 'perspective(1100px) ';
    if (!el.animate || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) { vuelta = !vuelta; pintar(); return; }
    girando = true;
    var a = el.animate([{ transform: P + 'rotateY(0deg)' }, { transform: P + 'rotateY(90deg)' }], { duration: 170, easing: 'ease-in', fill: 'forwards' });
    setTimeout(function () {
      vuelta = !vuelta; pintar(); a.cancel();
      el.animate([{ transform: P + 'rotateY(-90deg)' }, { transform: P + 'rotateY(0deg)' }], { duration: 200, easing: 'ease-out' });
      setTimeout(function () { girando = false; }, 200);
    }, 170);
  }
  function marcar(sabe) {
    if (!cola.length || i >= cola.length || !vuelta && false) return;
    var c = cola[i], e = estado(c);
    e.v++; if (sabe) { e.s++; sabidas++; } else { e.s = 0; e.f++; falladas++; var pos = Math.min(cola.length, i + 5); cola.splice(pos, 0, c); }
    prog[c.id] = e; hechas++; i++; vuelta = false; guardar(); pintar();
    var n = $('fa-card'); if (n.animate && !(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) n.animate([{ opacity: 0, transform: 'translateX(' + (sabe ? 28 : -28) + 'px)' }, { opacity: 1, transform: 'none' }], { duration: 200, easing: 'ease-out' });
  }
  function mover(d) { if (!cola.length) return; i = Math.max(0, Math.min(cola.length, i + d)); vuelta = false; pintar(); }

  /* controles */
  var sel = { modo: 'fa-modo', prio: 'fa-prio', tema: 'fa-tema', estado: 'fa-estado', sentido: 'fa-sentido' };
  Object.keys(sel).forEach(function (k) { var s = $(sel[k]); s.value = ajustes[k]; s.addEventListener('change', function () { ajustes[k] = s.value; guardar(); construir(); }); });
  $('fa-girar').addEventListener('click', girar);
  $('fa-card').addEventListener('click', function (ev) { if (!ev.target.closest('a')) girar(); });
  $('fa-no').addEventListener('click', function () { marcar(false); });
  $('fa-si').addEventListener('click', function () { marcar(true); });
  $('fa-prev').addEventListener('click', function () { mover(-1); });
  $('fa-sig').addEventListener('click', function () { mover(1); });
  $('fa-mas').addEventListener('click', function () { ajustes.tam = Math.min(1.8, ajustes.tam + 0.1); guardar(); pintar(); });
  $('fa-menos').addEventListener('click', function () { ajustes.tam = Math.max(0.7, ajustes.tam - 0.1); guardar(); pintar(); });
  $('fa-mezclar').addEventListener('click', construir);
  $('fa-repetir').addEventListener('click', function () { ajustes.estado = 'falladas'; $('fa-estado').value = 'falladas'; guardar(); construir(); });
  $('fa-reiniciar').addEventListener('click', function () { if (confirm('¿Borrar el progreso guardado en este dispositivo?')) { prog = {}; guardar(); construir(); } });
  document.addEventListener('keydown', function (ev) {
    if (/^(INPUT|SELECT|TEXTAREA)$/.test(ev.target.tagName)) return;
    var k = ev.key;
    if (k === ' ' || k === 'Enter') { ev.preventDefault(); girar(); }
    else if (k === 'ArrowLeft') mover(-1); else if (k === 'ArrowRight') mover(1);
    else if (k === '1' || k === 'j') { if (vuelta) marcar(false); } else if (k === '2' || k === 'k') { if (vuelta) marcar(true); }
  });
  /* gestos: deslizar a la izquierda = a repasar, a la derecha = la sé (solo con la respuesta a la vista) */
  var x0 = null, y0 = null;
  $('fa-card').addEventListener('touchstart', function (ev) { x0 = ev.touches[0].clientX; y0 = ev.touches[0].clientY; }, { passive: true });
  $('fa-card').addEventListener('touchend', function (ev) {
    if (x0 === null) return; var dx = ev.changedTouches[0].clientX - x0, dy = ev.changedTouches[0].clientY - y0; x0 = null;
    if (Math.abs(dx) > 70 && Math.abs(dx) > 1.5 * Math.abs(dy)) { ev.preventDefault(); if (vuelta) marcar(dx > 0); else mover(dx > 0 ? -1 : 1); }
  });

  /* resumen de dominio */
  function resumen() {
    var tot = datos.length, d = datos.filter(dominada).length, v = datos.filter(function (c) { return estado(c).v > 0; }).length;
    $('fa-global').textContent = 'Dominadas ' + d + ' de ' + tot + ' · vistas ' + v;
  }
  var guardarOrig = guardar; guardar = function () { guardarOrig(); resumen(); };
  resumen();
  construir();
})();
