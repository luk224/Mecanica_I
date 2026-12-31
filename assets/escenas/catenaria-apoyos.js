/* Catenaria entre dos apoyos a igual altura: efecto de la longitud, el vano y el peso (tema 8; U §5.6, pp. 212-216, y §5.7, pp. 216-219).
   params: {"dim":2}. Apoyos A(−d, 0) y B(d, 0), hilo homogéneo de peso p por unidad de longitud y longitud L.
   Con u = d/a, a = T0/p (parámetro):   L = 2 a sh u  ⇒  sh u / u = L / (2d)   (se resuelve por bisección);   a = d / u.
       T0 = p a,   flecha f = a (ch u − 1),   T_apoyo = T0 ch u = p (a + f) = √(T0² + (pL/2)²),   pendiente en el apoyo: tg α = sh u.
   Parábola con el mismo T0 y q = p (U §5.7):  f_par = d² / (2a),  T_par = T0 √(1 + u²).
   Ejemplo del pie de la figura: p = 15 N/m, 2d = 60 m, L = 62,53 m ⇒ a = 60 m, T0 = 900 N, f = 7,66 m, T_apoyo = 1014,9 N, f_par = 7,50 m, T_par = 1006,2 N
   (se comprueba con sympy en pruebas/numerico/t08.py). */
Interactivos.registrar('catenaria-apoyos', function (c) {
  var T = c.THREE, H = c.H, P = c.colores(), rad = Math.PI / 180, w = 0.32;
  var p = 15, vano = 60, L = 62.5314, listo = false;
  var cat, par, guia, apoyos, aT0, aTA, aTB, gA, gB, eT0, eTA, eTB, eF, sL;
  var lA = c.lectura('Parámetro T₀/p y tensión mínima T₀'), lF = c.lectura('Flecha de la catenaria  f = a (ch u − 1)'),
      lT = c.lectura('Tensión en los apoyos  T = T₀ ch u = p·y'), lP = c.lectura('Misma T₀ con parábola: flecha y tensión'),
      lD = c.lectura('Diferencia de flecha catenaria–parábola');
  var f1 = function (x) { return (Math.round(x * 10) / 10).toFixed(1).replace('.', ',').replace('-', '−'); };
  var f2 = function (x) { return (Math.round(x * 100) / 100).toFixed(2).replace('.', ',').replace('-', '−'); };

  function resolver(r) {                      /* sh u / u = r, r > 1 */
    var lo = 1e-6, hi = 12, m, i;
    for (i = 0; i < 80; i++) { m = (lo + hi) / 2; if (Math.sinh(m) / m < r) lo = m; else hi = m; }
    return (lo + hi) / 2;
  }
  function nuevo() {
    c.vista(-62, 62, -58, 14);
    guia = H.cinta(T, [], P.mut, w * 0.35, [1.2, 1.0]); guia.position.z = 0.05; c.scene.add(guia);
    par = H.cinta(T, [], P.E, w * 0.55, [1.6, 1.2]); par.position.z = 0.1; c.scene.add(par);
    cat = H.cinta(T, [], P.fg, w * 0.9); cat.position.z = 0.2; c.scene.add(cat);
    aT0 = H.flecha2D(T, P.A, w * 0.9); aTA = H.flecha2D(T, P.A, w * 0.9); aTB = H.flecha2D(T, P.A, w * 0.9);
    [aT0, aTA, aTB].forEach(function (a) { a.position.z = 0.3; c.scene.add(a); });
    gA = H.punto(T, 0, 0, w * 1.6, P.fg); gB = H.punto(T, 0, 0, w * 1.6, P.fg); gA.position.z = gB.position.z = 0.4; c.scene.add(gA); c.scene.add(gB);
    eT0 = c.etiqueta('T₀', 0, 0, 'l'); eTA = c.etiqueta('T', 0, 0, 'l'); eTB = c.etiqueta('T', 0, 0, 'l'); eF = c.etiqueta('f', 0, 0, 'l');
  }
  function calc() {
    if (!listo) return;
    var d = vano / 2, Lm = Math.max(L, vano * 1.0005), u = resolver(Lm / vano), a = d / u, T0 = p * a, f = a * (Math.cosh(u) - 1), TA = T0 * Math.cosh(u);
    var fp = d * d / (2 * a), Tp = T0 * Math.sqrt(1 + u * u), n = 80, i, x, ptsC = [], ptsP = [];
    for (i = 0; i <= n; i++) { x = -d + 2 * d * i / n; ptsC.push([x, a * (Math.cosh(x / a) - 1) - f]); ptsP.push([x, (x * x - d * d) / (2 * a)]); }
    c.vista(-(d + 22), d + 22, -(f + 12), 20);
    cat.set([ptsC]); par.set([ptsP]);
    guia.set([[[-d, 0], [d, 0]], [[0, 0], [0, -f]]]);
    var esc = Math.min(0.011, 20 / TA), k = function (t) { return esc * t; }, al = Math.atan(Math.sinh(u));   /* flechas a la misma escala; si T es muy grande se reduce para las dos */
    aT0.poner([0, -f], [k(T0), -f]);
    aTA.poner([-d, 0], [-d - k(TA) * Math.cos(al), k(TA) * Math.sin(al)]);
    aTB.poner([d, 0], [d + k(TA) * Math.cos(al), k(TA) * Math.sin(al)]);
    gA.position.x = -d; gB.position.x = d;
    eT0.mover(k(T0) + 2, -f - 2.4); eTA.mover(-d - k(TA) * Math.cos(al) - 2.5, k(TA) * Math.sin(al) + 1); eTB.mover(d + k(TA) * Math.cos(al) + 0.8, k(TA) * Math.sin(al) + 1);
    eF.mover(1.5, -f / 2);
    lA(f1(a) + ' m   y   T₀ = ' + f1(T0) + ' N');
    lF(f2(f) + ' m   (L = ' + f2(Lm) + ' m' + (L < vano * 1.0005 ? ' = 2d, el mínimo' : '') + ', vano ' + f1(vano) + ' m)');
    lT(f1(TA) + ' N   (ángulo con la horizontal: ' + f1(al / rad) + '°)');
    lP(f2(fp) + ' m   y   ' + f1(Tp) + ' N');
    lD(f1(100 * (f - fp) / f) + ' %');
  }
  c.slider('Separación entre apoyos 2d (m)', 20, 100, 1, vano, function (v) { vano = v; calc(); }, function (v) { return f1(v) + ' m'; });
  sL = c.slider('Longitud del hilo L (m)', 20, 150, 0.0001, L, function (v) { L = v; calc(); }, function (v) { return v < vano * 1.0005 ? f2(vano * 1.0005) + ' m (mínimo: L ≥ 2d)' : f2(v) + ' m'; });
  c.slider('Peso por unidad de longitud p (N/m)', 5, 30, 0.5, p, function (v) { p = v; calc(); }, function (v) { return f1(v) + ' N/m'; });
  c.leyenda([['var(--fg)', 'catenaria (hilo pesado)', 'linea'], ['var(--E)', 'parábola con el mismo T₀ (a trazos)', 'linea'], ['var(--A)', 'tensión T₀ y T (a la misma escala; se reduce si son muy grandes)', 'linea'], ['var(--mut)', 'flecha f y cuerda AB', 'linea']]);
  c.alCambiarTema(function (pp) {
    P = pp; c.renderer.setClearColor(pp.bg);
    if (!listo) return;
    cat.material.color.set(pp.fg); par.material.color.set(pp.E); guia.material.color.set(pp.mut);
    [aT0, aTA, aTB].forEach(function (a) { a.material.color.set(pp.A); }); gA.material.color.set(pp.fg); gB.material.color.set(pp.fg); calc();
  });
  nuevo(); listo = true; calc();
});
