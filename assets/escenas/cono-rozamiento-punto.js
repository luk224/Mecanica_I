/* Punto sobre una superficie con rozamiento: cono de rozamiento y condición α ≤ φ (tema 6; U §4.6, pp. 160-162, y §4.7, pp. 162-164).
   params: {"dim":2}. Superficie horizontal (y = 0, normal n = +y); la fuerza activa F (módulo F, dirección α respecto a −n) empuja contra ella:
       F = F (sen α, −cos α),   F_n = F cos α,   F_t = F |sen α|   (componentes normal y tangencial).
   Equilibrio (F + N + F_r = 0): N = F_n, F_r = F_t, y F_r ≤ μ N  ⇔  F_t ≤ μ F_n  ⇔  tg α ≤ μ = tg φ  ⇔  |α| ≤ φ,   con φ = arctg μ.
   La reacción total R = N + F_r = −F debe caer dentro del cono de eje la normal y semiángulo φ; el resultado NO depende del módulo F.
   Ejemplo del pie de la figura: μ = 0,6, F = 10 N, α = 25° ⇒ F_n = 9,06 N, F_t = 4,23 N, μ N = 5,44 N, φ = 30,96° (se comprueba con sympy en pruebas/numerico/t06.py). */
Interactivos.registrar('cono-rozamiento-punto', function (c) {
  var T = c.THREE, H = c.H, P = c.colores(), rad = Math.PI / 180, K = 0.2, w = 0.035;
  var al = 25, mu = 0.6, F = 10, listo = false;
  var sAl, suelo, hach, coneL, coneD, guias, aF, aFn, aFt, aR, gP;
  var eF, eFn, eFt, eR, eCono;
  var lN = c.lectura('Componente normal  Fₙ = F cos α  (la normal N la iguala)'), lT = c.lectura('Componente tangencial  Fₜ = F sen α  (rozamiento necesario)'),
      lMax = c.lectura('Rozamiento máximo  μ N'), lAng = c.lectura('Ángulo de F con la normal α  y  ángulo de rozamiento φ = arctg μ'),
      lE = c.lectura('¿Equilibrio?');
  var f1 = function (x) { return (Math.round(x * 10) / 10).toFixed(1).replace('.', ',').replace('-', '−'); };
  var f2 = function (x) { return (Math.round(x * 100) / 100).toFixed(2).replace('.', ',').replace('-', '−'); };

  function nuevo() {
    c.vista(-4.6, 4.6, -3.3, 3.0);
    suelo = H.cinta(T, [[[-4.3, 0], [4.3, 0]]], P.fg, w * 1.5); c.scene.add(suelo);
    var hs = [], x; for (x = -4.2; x < 4.3; x += 0.3) hs.push([[x, 0], [x - 0.2, -0.2]]);
    hach = H.cinta(T, hs, P.mut, w * 0.6); c.scene.add(hach);
    coneL = H.cinta(T, [], P.E, w * 1.0); coneL.position.z = 0.05; c.scene.add(coneL);
    coneD = H.cinta(T, [], P.E, w * 0.7, [0.12, 0.09]); coneD.position.z = 0.05; c.scene.add(coneD);
    guias = H.cinta(T, [], P.mut, w * 0.6, [0.12, 0.09]); guias.position.z = 0.06; c.scene.add(guias);
    aFn = H.flecha2D(T, P.S, w * 1.5); aFt = H.flecha2D(T, P.L, w * 1.5); aF = H.flecha2D(T, P.fg, w * 2.0); aR = H.flecha2D(T, P.A, w * 1.8);
    [aFn, aFt, aR, aF].forEach(function (a, i) { a.position.z = 0.3 + i * 0.01; c.scene.add(a); });
    gP = H.punto(T, 0, 0, w * 2.6, P.fg); gP.position.z = 0.6; c.scene.add(gP);
    eF = c.etiqueta('F', 0, 0, 'l'); eFn = c.etiqueta('Fₙ', 0, 0, 'l'); eFt = c.etiqueta('Fₜ', 0, 0, 'l'); eR = c.etiqueta('R = −F', 0, 0, 'l');
    eCono = c.etiqueta('cono de rozamiento', 0, 0, 'l');
  }
  function calc() {
    if (!listo) return;
    var a = al * rad, phi = Math.atan(mu), Fn = F * Math.cos(a), Ft = F * Math.abs(Math.sin(a)), s = a >= 0 ? 1 : -1;
    var fx = K * F * Math.sin(a), fy = -K * F * Math.cos(a), ok = Math.abs(a) <= phi + 1e-9, Lc = 2.9;
    coneL.set([[[-Lc * Math.sin(phi), -Lc * Math.cos(phi)], [0, 0], [Lc * Math.sin(phi), -Lc * Math.cos(phi)]]]);
    coneD.set([[[-1.3 * Math.sin(phi), 1.3 * Math.cos(phi)], [0, 0], [1.3 * Math.sin(phi), 1.3 * Math.cos(phi)]]]);
    guias.set([[[0, 0], [0, -2.9]], [[0, fy], [fx, fy]], [[fx, 0], [fx, fy]]]);
    aF.poner([0, 0], [fx, fy]); aFn.poner([0, 0], [0, fy]); aFt.poner([0, 0], [fx, 0]);
    aR.poner([0, 0], [-fx, -fy]);
    aR.material.color.set(ok ? P.A : P.W); aF.material.color.set(ok ? P.fg : P.W);
    eF.mover(fx + 0.12 * s, fy - 0.08); eFn.mover(-0.1, fy * 0.55); eFt.mover(fx * 0.5, 0.28); eR.mover(-fx + 0.12 * s, -fy + 0.1);
    eCono.mover(-4.4, -3.1);
    /* sin rótulo en las flechas casi nulas (α ≈ 0 deja Fₜ sin longitud; α ≈ ±85° deja Fₙ sobre el punto) */
    eFn.ver(Math.abs(fy) > 0.4); eFt.ver(Math.abs(fx) > 0.4);
    lN(f2(Fn) + ' N');
    lT(f2(Ft) + ' N');
    lMax(f2(mu * Fn) + ' N   (μ = ' + f2(mu) + ')');
    lAng(f1(Math.abs(al)) + '°  frente a  φ = ' + f2(phi / rad) + '°');
    lE(ok ? 'Sí: α ≤ φ, Fₜ ≤ μ N, R dentro del cono' : 'No: α > φ, Fₜ > μ N, R fuera del cono: desliza');
  }
  sAl = c.slider('Ángulo α de F con la normal (°)', -85, 85, 0.5, al, function (v) { al = v; calc(); }, function (v) { return f1(v) + '°'; });
  c.slider('Coeficiente de rozamiento μ', 0.1, 1.2, 0.01, mu, function (v) { mu = v; calc(); }, function (v) { return f2(v); });
  c.slider('Módulo de la fuerza F (N)', 2, 14, 0.5, F, function (v) { F = v; calc(); }, function (v) { return f1(v) + ' N'; });
  c.agarres([
    { titulo: 'Arrastra la punta de F: ángulo α', x: function () { return [K * F * Math.sin(al * rad), -K * F * Math.cos(al * rad)]; },
      mover: function (wx, wy) { c.fijar(sAl, Math.atan2(wx, Math.max(0.05, -wy)) / rad); } }
  ]);
  c.leyenda([['var(--mut)', 'superficie y normal', 'linea'], ['var(--fg)', 'fuerza activa F (roja si desliza)', 'linea'], ['var(--U)', 'componente normal Fₙ', 'linea'],
             ['var(--X)', 'componente tangencial Fₜ', 'linea'], ['var(--A)', 'reacción total R = N + Fᵣ = −F (roja si desliza)', 'linea'], ['var(--E)', 'cono de rozamiento (tg φ = μ)', 'linea']]);
  c.alCambiarTema(function (p) {
    P = p; c.renderer.setClearColor(p.bg);
    if (!listo) return;
    suelo.material.color.set(p.fg); hach.material.color.set(p.mut); coneL.material.color.set(p.E); coneD.material.color.set(p.E);
    guias.material.color.set(p.mut); aFn.material.color.set(p.S); aFt.material.color.set(p.L); gP.material.color.set(p.fg); calc();
  });
  nuevo(); listo = true; calc();
});
