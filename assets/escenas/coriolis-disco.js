/* Coriolis en un disco que gira (tema 3, U §2.4, p. 77 y §2.5, p. 80). params: {"dim":2}. Vista desde el suelo.
   El disco gira con ω constante (antihorario) y un punto recorre una ranura radial con velocidad relativa constante v_r:
       r(t) = r0 + v_r t,   θ = ω t,   P = r (cos θ, sen θ),   u_r = (cos θ, sen θ),   u_θ = (−sen θ, cos θ).
   Velocidades:    v_r = v_r u_r,   v_arr = ω r u_θ,   v = v_r + v_arr.
   Aceleraciones:  a_arr = −ω² r u_r,   a_r = 0,   a_c = 2 ω v_r u_θ,   a = a_arr + a_c = (r̈ − r θ̇²) u_r + (2 ṙ θ̇) u_θ   (polares, U §2.5).
   Ejemplo del pie de la figura: ω = 1,2 rad/s, v_r = 0,4 m/s, r0 = 0,15 m, t = 2 s ⇒ r = 0,95 m, a_arr = 1,368, a_c = 0,96, |a| = 1,671 m/s²
   (se comprueba con sympy en pruebas/numerico/t03.py). */
Interactivos.registrar('coriolis-disco', function (c) {
  var T = c.THREE, H = c.H, P = c.colores(), RD = 2.2, R0 = 0.15, w = 1.2, vr = 0.4, t = 2, modo = 1, listo = false, W = 0.035;
  var Kv0 = 1.5, Ka = 0.5, Kv = Kv0, LMAX = 2.6;   // Kv: m/s → unidades de dibujo (se reduce si la flecha no cabe)
  var borde, ranura, huella, pto, fRad, fArr, fTot, aRad, aArr, aCor, aTot, lP;
  var lR = c.lectura('Posición del punto: r y ángulo girado θ = ωt'), lVa = c.lectura('Velocidad de arrastre ωr y relativa'),
      lA1 = c.lectura('Aceleración de arrastre ω²r (hacia el centro)'), lA2 = c.lectura('Aceleración de Coriolis 2ω por la v relativa (tangente)'),
      lA3 = c.lectura('Aceleración absoluta |a| (sin aceleración relativa)');
  var f2 = function (x) { return (Math.round(x * 100) / 100).toFixed(2).replace('-', '−').replace('.', ','); };
  var f0 = function (x) { return String(Math.round(x)).replace('-', '−'); };

  function nuevo() {
    c.vista(-3.1, 3.1, -2.6, 2.6);
    var circ = [], i; for (i = 0; i <= 90; i++) circ.push([RD * Math.cos(2 * Math.PI * i / 90), RD * Math.sin(2 * Math.PI * i / 90)]);
    borde = H.cinta(T, [circ], P.mut, W); c.scene.add(borde);
    ranura = H.cinta(T, [], P.mut, W * 3); ranura.position.z = 0.05; c.scene.add(ranura);
    huella = H.cinta(T, [], P.fg, W * 1.4); huella.position.z = 0.1; c.scene.add(huella);
    pto = H.punto(T, 0, 0, W * 3, P.fg); pto.position.z = 0.6; c.scene.add(pto);
    var o = H.punto(T, 0, 0, W * 1.8, P.fg); o.position.z = 0.2; c.scene.add(o);
    fRad = H.flecha2D(T, P.L, W * 1.7); fArr = H.flecha2D(T, P.A, W * 1.7); fTot = H.flecha2D(T, P.acc, W * 2);
    aRad = H.flecha2D(T, P.A, W * 1.7); aCor = H.flecha2D(T, P.E, W * 1.7); aTot = H.flecha2D(T, P.acc, W * 2);
    [fRad, fArr, fTot, aRad, aCor, aTot].forEach(function (f, k) { f.position.z = 0.3 + 0.01 * k; c.scene.add(f); });
    lP = c.etiqueta('P', 0, 0, 'l');
  }
  function calc() {
    if (!listo) return;
    var th = w * t, r = R0 + vr * t, ur = [Math.cos(th), Math.sin(th)], ut = [-Math.sin(th), Math.cos(th)], p = [r * ur[0], r * ur[1]];
    var vA = w * r, aA = w * w * r, aC = 2 * w * vr, aM = Math.sqrt(aA * aA + aC * aC);
    var pts = [], n, s, rs; for (n = 0; n <= 120; n++) { s = t * n / 120; rs = R0 + vr * s; pts.push([rs * Math.cos(w * s), rs * Math.sin(w * s)]); }
    huella.set([pts]);
    ranura.set([[[0, 0], [RD * ur[0], RD * ur[1]]]]);
    pto.mover(p[0], p[1]);
    var V = modo === 0, A = modo === 1;
    [fRad, fArr, fTot].forEach(function (f) { f.visible = V; }); [aRad, aCor, aTot].forEach(function (f) { f.visible = A; });
    Kv = Math.min(Kv0, LMAX / Math.max(1e-9, Math.sqrt(vr * vr + vA * vA)));
    if (V) {
      fRad.poner(p, [p[0] + Kv * vr * ur[0], p[1] + Kv * vr * ur[1]]);
      fArr.poner(p, [p[0] + Kv * vA * ut[0], p[1] + Kv * vA * ut[1]]);
      fTot.poner(p, [p[0] + Kv * (vr * ur[0] + vA * ut[0]), p[1] + Kv * (vr * ur[1] + vA * ut[1])]);
    } else {
      fRad.poner(p, p); fArr.poner(p, p); fTot.poner(p, p);
    }
    if (!A) { aRad.poner(p, p); aCor.poner(p, p); aTot.poner(p, p); }
    if (A) {
      aRad.poner(p, [p[0] - Ka * aA * ur[0], p[1] - Ka * aA * ur[1]]);
      aCor.poner(p, [p[0] + Ka * aC * ut[0], p[1] + Ka * aC * ut[1]]);
      aTot.poner(p, [p[0] + Ka * (-aA * ur[0] + aC * ut[0]), p[1] + Ka * (-aA * ur[1] + aC * ut[1])]);
    }
    lP.mover(p[0] + 0.1, p[1] + 0.12);
    lR('r = ' + f2(r) + ' m;  θ = ' + f0(th * 180 / Math.PI) + '°');
    lVa(f2(vA) + ' m/s  y  ' + f2(vr) + ' m/s');
    lA1(f2(aA) + ' m/s²');
    lA2(f2(aC) + ' m/s²' + (w * vr < 1e-9 ? '  (se anula: ω = 0 o v relativa = 0)' : ''));
    lA3(f2(aM) + ' m/s²  (la de arrastre ⟂ la de Coriolis, se suman en módulo con Pitágoras)');
  }
  nuevo(); listo = true;
  c.selector('Magnitud que se dibuja', ['Velocidades (relativa, de arrastre, absoluta)', 'Aceleraciones (de arrastre, de Coriolis, absoluta)'], modo, function (i) { modo = i; calc(); });
  c.slider('Velocidad angular del disco ω (rad/s)', 0, 2, 0.05, w, function (v) { w = v; calc(); }, f2);
  c.slider('Velocidad relativa (m/s)', 0, 0.5, 0.01, vr, function (v) { vr = v; calc(); }, f2);
  c.reproductor({ max: 4, valor: t, paso: 0.02, vel: 0.8, ciclico: true, etiqueta: 'Tiempo', fmt: function (v) { return f2(v) + ' s'; }, cb: function (v) { t = v; calc(); } });
  c.leyenda([['var(--mut)', 'disco y ranura radial', 'linea'], ['var(--fg)', 'trayectoria absoluta (espiral)', 'linea'], ['var(--X)', 'velocidad relativa', 'linea'], ['var(--A)', 'velocidad y aceleración de arrastre', 'linea'],
             ['var(--E)', 'aceleración de Coriolis 2ω × v relativa', 'linea'], ['var(--acc)', 'v y a (absolutas)', 'linea']]);
  c.alCambiarTema(function (q) {
    P = q; c.renderer.setClearColor(q.bg);
    if (!listo) return;
    borde.material.color.set(q.mut); ranura.material.color.set(q.mut); huella.material.color.set(q.fg); pto.material.color.set(q.fg);
    fRad.material.color.set(q.L); fArr.material.color.set(q.A); fTot.material.color.set(q.acc); aRad.material.color.set(q.A); aCor.material.color.set(q.E); aTot.material.color.set(q.acc);
  });
  calc();
});
