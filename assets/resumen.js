// Comportamiento compartido: KaTeX, índice lateral, panel de fuentes, tema claro/oscuro, soluciones.
(function () {
  var d = document;
  /* Pantalla dividida / giro del iPad: el navegador a veces conserva un viewport de maquetación más ancho que la ventana
     y el texto queda cortado por la derecha. Se ajusta la anchura de la página a la ventana visible (sin zoom) en cada cambio. */
  function ajustarAncho() {
    try {
      var vv = window.visualViewport, w = Math.round(vv ? vv.width * vv.scale : window.innerWidth);
      if (!vv || vv.scale < 1.02) d.documentElement.style.setProperty('--vw', Math.min(w, d.documentElement.clientWidth || w) + 'px');
    } catch (x) {}
  }
  ajustarAncho();
  window.addEventListener('resize', ajustarAncho);
  window.addEventListener('orientationchange', function () { setTimeout(ajustarAncho, 250); });
  if (window.visualViewport) window.visualViewport.addEventListener('resize', ajustarAncho);
  /* «← Índice de temas»: recuerda de qué tema se viene para que el índice haga scroll hasta su tarjeta */
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href$="index.html"]');
    if (a) try { sessionStorage.setItem('volverA', location.pathname); } catch (x) {}
  });
  try { var t0 = localStorage.getItem('tema'); if (t0) d.documentElement.setAttribute('data-theme', t0); } catch (e) {}
  function ready(f) { d.readyState !== 'loading' ? f() : d.addEventListener('DOMContentLoaded', f); }
  ready(function () {
    try {
      if (window.renderMathInElement) renderMathInElement(d.body, {
        delimiters: [{ left: '$$', right: '$$', display: true }, { left: '\\[', right: '\\]', display: true },
                     { left: '$', right: '$', display: false }, { left: '\\(', right: '\\)', display: false }],
        throwOnError: false, ignoredTags: ['script', 'style', 'textarea', 'code'],
        macros: { '\\sin': '\\operatorname{sen}', '\\lim': '\\mathop{\\operatorname{lim}}\\limits' } /* subíndice siempre debajo de «lim», también en línea */
      });
    } catch (e) {}
    /* Fórmulas en línea y tablas más anchas que la columna (iPad en vertical, móvil): se vuelven desplazables en vez de ensanchar la página,
       que en Safari de iOS obliga a hacer zoom horizontal */
    function contener() {
      var mn = d.querySelector('main'); if (!mn) return;
      var borde = mn.getBoundingClientRect().right + 1;
      d.querySelectorAll('main span.katex').forEach(function (k) {
        if (k.closest('.katex-display, .kx-scroll') || k.getBoundingClientRect().right <= borde) return;
        var w = d.createElement('span'); w.className = 'kx-scroll'; k.parentNode.insertBefore(w, k); w.appendChild(k);
      });
      d.querySelectorAll('main table').forEach(function (t) {
        if (!t.classList.contains('tb-scroll') && t.scrollWidth > t.parentElement.clientWidth + 1) t.classList.add('tb-scroll');
      });
    }
    contener(); window.addEventListener('load', contener);
    var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(contener, 200); });
    var toc = d.querySelector('.side-toc');
    var hs = [].slice.call(d.querySelectorAll('main h2[id]'));
    if (toc) hs.forEach(function (h) {
      var a = d.createElement('a'); a.href = '#' + h.id;
      var c = h.cloneNode(true); c.querySelectorAll('.src').forEach(function (x) { x.remove(); }); c.querySelectorAll('.katex-mathml').forEach(function (x) { x.remove(); });
      var n = c.querySelector('.n'); var num = n ? n.textContent.trim() + ' ' : ''; if (n) n.remove();
      a.textContent = num + c.textContent.replace(/\s+/g, ' ').trim(); toc.appendChild(a);
    });
    if ('IntersectionObserver' in window && toc) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) toc.querySelectorAll('a').forEach(function (a) {
          a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id); }); });
      }, { rootMargin: '-20% 0px -70% 0px' });
      hs.forEach(function (h) { io.observe(h); });
    }
    var tocLinks = toc ? [].slice.call(toc.querySelectorAll('a')) : [];
    if (tocLinks.length) {
      var mn = d.createElement('div'); mn.className = 'mnav';
      mn.innerHTML = '<button type="button" class="mnav-btn" aria-expanded="false" aria-controls="mnav-list">☰ Apartados</button><nav id="mnav-list" class="mnav-list" aria-label="Apartados del tema" hidden></nav>';
      var list = mn.querySelector('nav'), mb = mn.querySelector('button');
      tocLinks.forEach(function (a) { var c = d.createElement('a'); c.href = a.getAttribute('href'); c.textContent = a.textContent; list.appendChild(c); });
      function setOpen(o) { list.hidden = !o; mb.setAttribute('aria-expanded', o ? 'true' : 'false');
        if (o) { var cur = null; hs.forEach(function (h) { if (h.getBoundingClientRect().top < 120) cur = h.id; });
          [].forEach.call(list.children, function (x) { var on = x.getAttribute('href') === '#' + cur; x.classList.toggle('on', on); if (on) x.scrollIntoView({ block: 'center' }); }); } }
      mb.addEventListener('click', function (e) { e.stopPropagation(); setOpen(list.hidden); });
      list.addEventListener('click', function (e) { if (e.target.tagName === 'A') setOpen(false); });
      d.addEventListener('click', function (e) { if (!mn.contains(e.target)) setOpen(false); });
      d.addEventListener('keydown', function (e) { if (e.key === 'Escape') setOpen(false); });
      d.body.appendChild(mn);
    }
    var panel = d.getElementById('panel-fuentes');
    if (panel) {
      var seen = {}, ul = d.createElement('ul');
      d.querySelectorAll('main .src').forEach(function (s) {
        if (panel.contains(s) || s.closest('.legend')) return;
        var k = s.dataset.l + '|' + s.dataset.ref; if (seen[k]) return; seen[k] = 1;
        var li = d.createElement('li'), c = s.cloneNode(true);
        li.appendChild(c); li.appendChild(d.createTextNode(' ' + s.dataset.ref)); ul.appendChild(li);
      });
      panel.appendChild(ul);
    }
    d.querySelectorAll('.src').forEach(function (s) { s.tabIndex = 0; s.setAttribute('aria-label', s.dataset.ref); });
    var bt = d.getElementById('btn-tema');
    if (bt && !d.getElementById('btn-imprimir')) {
      var bi = d.createElement('button'); bi.id = 'btn-imprimir'; bi.type = 'button'; bi.textContent = 'Imprimir / PDF';
      bi.title = 'Abre el diálogo de impresión (A4, blanco y negro, sin fuentes ni «fuera de examen»)';
      bi.addEventListener('click', function () { window.print(); });
      bt.parentNode.insertBefore(bi, bt); bt.parentNode.insertBefore(d.createTextNode(' '), bt);
      var bc = d.createElement('button'); bc.id = 'btn-imprimir-color'; bc.type = 'button'; bc.textContent = 'Imprimir en color';
      bc.title = 'Igual, pero conservando los colores (activa «Gráficos de fondo» en el diálogo)';
      bc.addEventListener('click', function () { d.documentElement.classList.add('print-color'); window.print(); });
      window.addEventListener('afterprint', function () { d.documentElement.classList.remove('print-color'); });
      bt.parentNode.insertBefore(bc, bt); bt.parentNode.insertBefore(d.createTextNode(' '), bt);
    }
    /* Fuentes (U/E/X/P junto a cada párrafo, leyenda, tabla final): ocultas por defecto; el botón las muestra y se recuerda */
    d.querySelectorAll('.chips span').forEach(function (c) { if (/Libro oficial|solucionario|Ejercicios del libro/i.test(c.textContent)) c.classList.add('fuente-chip'); });
    var bt2 = d.getElementById('btn-tema');
    if (bt2 && d.querySelector('main .src')) {
      var bf = d.createElement('button'); bf.id = 'btn-fuentes'; bf.type = 'button';
      function setF(v, guarda) {
        d.documentElement.classList.toggle('con-fuentes', v); bf.setAttribute('aria-pressed', v ? 'true' : 'false');
        bf.textContent = v ? 'Ocultar fuentes' : 'Mostrar fuentes';
        if (guarda) { try { localStorage.setItem('fuentes', v ? '1' : '0'); } catch (e) {} }
        if (window.aplicaVistas) window.aplicaVistas();
      }
      bf.title = 'Muestra u oculta la fuente (libro, ejercicio del libro, examen) de cada párrafo';
      bf.addEventListener('click', function () { setF(!d.documentElement.classList.contains('con-fuentes'), true); });
      bt2.parentNode.insertBefore(bf, bt2); bt2.parentNode.insertBefore(d.createTextNode(' '), bt2);
      var v0 = false; try { v0 = localStorage.getItem('fuentes') === '1'; } catch (e) {}
      setF(v0, false);
    }
    var btn = d.getElementById('btn-tema');
    if (btn) btn.addEventListener('click', function () {
      var r = d.documentElement, cur = r.getAttribute('data-theme');
      var dark = cur === 'dark';
      r.setAttribute('data-theme', dark ? 'light' : 'dark');
      try { localStorage.setItem('tema', dark ? 'light' : 'dark'); } catch (e) {}
    });
    var all = d.getElementById('btn-sol');
    if (all) { var open = false; all.addEventListener('click', function () {
      open = !open; d.querySelectorAll('details.sol').forEach(function (x) { x.open = open; });
      all.textContent = open ? 'Ocultar soluciones' : 'Mostrar soluciones'; }); }
    function abrirSoluciones() { d.querySelectorAll('details.sol').forEach(function (x) { x.open = true; }); }
    if (matchMedia('print').matches) abrirSoluciones();
    function ocultarNotasDeFuentes() {
      var RE = /errata|omisi[oó]n|omisiones|avisos? sobre (el libro|la fuente|las fuentes|los libros)|nota sobre (el libro|las erratas)|error del libro|soluci[oó]n (del libro|impresa|oficial)|solucionario|c[oó]mo (lo cuenta|se lee en|leer las fuentes)|seg[uú]n Lay|^Lay\b|Lay lo|si lees Lay|otro libro|cada libro|frente a (Stewart|Larson)|cuidado con el nombre|relaci[oó]n con el libro|aviso de notaci[oó]n|NO es notaci[oó]n de U|misma idea, con las cifras de Lay|cu[oó]mo lo cuenta Lay|temario no est[aá] en el libro|convenios y errores de los libros|variante de Larson|aviso sobre la fuente|no coinciden|error en E(?![a-zñ])|fallo de la soluci[oó]n|errores? de la soluci[oó]n|comentario sobre la soluci[oó]n/i;
      d.querySelectorAll('.box').forEach(function (b) {
        if (b.classList.contains('ex')) return;
        var h = b.querySelector(':scope > .h, :scope > .box-h, :scope > b:first-child');
        if (h && (RE.test(h.textContent.trim()) || (/^nota/i.test(h.textContent.trim()) && /errata/i.test(b.textContent)))) b.classList.add('no-print');
      });
      /* secciones enteras que solo comparan libros («Tabla Lay ↔ U…») */
      d.querySelectorAll('h2').forEach(function (h2) {
        if (!/Lay\s*↔\s*U|Lay ↔ U|correspondencia Lay/.test(h2.textContent)) return;
        for (var e = h2; e && !(e !== h2 && e.tagName === 'H2'); e = e.nextElementSibling) e.classList.add('no-print');
      });
      /* párrafos/items que empiezan por «Errata(s)…» */
      d.querySelectorAll('p, li').forEach(function (x) {
        if (x.closest('.no-print')) return;
        var f = x.firstElementChild, tx = x.textContent.trim();
        if (/^\(?(errata|erratas)/i.test(tx) || (f && /^(b|strong)$/i.test(f.tagName) && /^\(?errata/i.test(f.textContent.trim()) && tx.indexOf(f.textContent.trim()) === 0)) x.classList.add('no-print');
      });
      /* fuentes citadas en la cabecera (se conserva solo el tiempo de estudio) y fila del índice que comenta Lay */
      d.querySelectorAll('.chips span').forEach(function (c) { if (c.textContent.indexOf('⏱') < 0) c.classList.add('no-print'); });
      d.querySelectorAll('tr').forEach(function (r) { if (/Lay\s*↔\s*U|correspondencia Lay/.test(r.textContent)) r.classList.add('no-print'); });
      d.querySelectorAll('details.sol > summary').forEach(function (s) {
        var w = d.createTreeWalker(s, NodeFilter.SHOW_TEXT), n;
        while ((n = w.nextNode())) n.nodeValue = n.nodeValue.replace(/\s*\([^()]*errata[^()]*\)/gi, '');
      });
    }
    window.ocultarNotasDeFuentes = ocultarNotasDeFuentes;
    window.addEventListener('beforeprint', function () { d.querySelectorAll('details.sol, details.pasos').forEach(function (x) { x.open = true; }); ocultarNotasDeFuentes(); });
  });
})();
