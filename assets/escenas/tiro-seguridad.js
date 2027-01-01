/* Tiro de un punto pesado: parábola del vacío, parábola de seguridad y efecto de una resistencia proporcional a la velocidad (tema 9; U §6.10, pp. 265-268, y §6.11, pp. 268-271).
   params: {"dim":2}. Origen en el punto de lanzamiento, OX horizontal, OY vertical hacia arriba; velocidad inicial v0 con ángulo α sobre la horizontal.
   Vacío (U §6.10):  x = v0 cos α t,  y = v0 sen α t − g t²/2;   alcance v0² sen 2α / g;   altura máxima v0² sen²α / (2g);
       parábola de seguridad (envolvente de todas las trayectorias con el mismo v0):  y = (v0⁴ − g²x²)/(2 g v0²), vértice v0²/(2g) y alcance máximo v0²/g.
   Resistencia R = m k v (ejercicio 6.1 de U, p. 272), k en s⁻¹:
       x = v0 cos α (1 − e^(−kt))/k,   y = (v0 sen α/k + g/k²)(1 − e^(−kt)) − g t/k,   asíntota vertical x = v0 cos α / k,   velocidad límite g/k.
   Todo se dibuja en unidades de v0²/g para que la vista no cambie al mover v0 (el dibujo es semejante; las lecturas dan los metros).
   Ejemplo del pie de la figura: v0 = 20 m/s, α = 60°, k = 0,5 s⁻¹ ⇒ alcance en el vacío 35,35 m, con resistencia 15,24 m, asíntota x = 20 m, velocidad límite 19,6 m/s,
   altura máxima en el vacío 15,31 m, vértice de la parábola de seguridad 20,41 m y alcance máximo 40,82 m (se comprueba con sympy en pruebas/numerico/t09.py). */
Interactivos.registrar('tiro-seguridad', function (c) {
  var T = c.THREE, H = c.H, P = c.colores(), rad = Math.PI / 180, g = 9.8, w = 0.0085;
  var al = 60, v0 = 20, k = 0.5, listo = false;
  var tv, tr, sg, asi, aV, gL, gR, ej;
  var eV, eR, eS, eA, eVac;
  var lA = c.lectura('Alcance en el vacío  v₀² sen 2α / g   (altura máxima v₀² sen²α / 2g)'),
      lR = c.lectura('Alcance con resistencia  (R = m k v)'),
      lS = c.lectura('Parábola de seguridad: vértice v₀²/2g  y  alcance máximo v₀²/g'),
      lAs = c.lectura('Asíntota vertical  x = v₀ cos α / k   y velocidad límite g/k');
  var f1 = function (x) { return (Math.round(x * 10) / 10).toFixed(1).replace('.', ',').replace('-', '−'); };
  var f2 = function (x) { return (Math.round(x * 100) / 100).toFixed(2).replace('.', ',').replace('-', '−'); };

  function nuevo() {
    c.vista(-0.12, 1.12, -0.1, 0.62);
    ej = H.cinta(T, [[[-0.12, 0], [1.12, 0]], [[0, -0.1], [0, 0.62]]], P.mut, w * 0.6); ej.position.z = -0.1; c.scene.add(ej);
    sg = H.cinta(T, [], P.A, w * 0.8, [0.02, 0.014]); sg.position.z = 0.05; c.scene.add(sg);
    asi = H.cinta(T, [], P.L, w * 0.7, [0.014, 0.012]); asi.position.z = 0.06; c.scene.add(asi);
    tv = H.cinta(T, [], P.E, w * 0.9, [0.03, 0.02]); tv.position.z = 0.1; c.scene.add(tv);
    tr = H.cinta(T, [], P.S, w * 1.5); tr.position.z = 0.2; c.scene.add(tr);
    aV = H.flecha2D(T, P.L, w * 1.5); aV.position.z = 0.3; c.scene.add(aV);
    gL = H.punto(T, 0, 0, w * 1.8, P.fg); gL.position.z = 0.4; c.scene.add(gL);
    gR = H.punto(T, 0, 0, w * 1.8, P.S); gR.position.z = 0.4; c.scene.add(gR);
    eV = c.etiqueta('v₀', 0, 0, 'l'); eR = c.etiqueta('con resistencia', 0, 0, 'l'); eS = c.etiqueta('parábola de seguridad', 0, 0, 'l');
    eA = c.etiqueta('asíntota', 0, 0, 'l'); eVac = c.etiqueta('vacío', 0, 0, 'l');
  }
  function calc() {
    if (!listo) return;
    var a = al * rad, s = Math.sin(a), co = Math.cos(a), X = v0 * v0 / g;          /* unidad de longitud */
    var Rv = X * Math.sin(2 * a), hv = X * s * s / 2, i, n = 120, pv = [], pr = [], ps = [], xs, ys, tt;
    for (i = 0; i <= n; i++) { xs = Rv * i / n; pv.push([xs / X, (xs * Math.tan(a) - g * xs * xs / (2 * v0 * v0 * co * co)) / X]); }
    for (i = 0; i <= 160; i++) { xs = -0.12 * X + (1.24 * X) * i / 160; ys = (v0 * v0 * v0 * v0 - g * g * xs * xs) / (2 * g * v0 * v0); if (ys >= -0.1 * X) ps.push([xs / X, ys / X]); }
    var Rk = Rv, xa = null, vl = null;
    if (k > 0) {
      var xf = function (t) { return v0 * co / k * (1 - Math.exp(-k * t)); };
      var yf = function (t) { return (v0 * s / k + g / (k * k)) * (1 - Math.exp(-k * t)) - g * t / k; };
      var ts = Math.log(1 + k * v0 * s / g) / k, lo = ts, hi = ts + 1;
      while (yf(hi) > 0) hi *= 2;
      for (i = 0; i < 70; i++) { tt = (lo + hi) / 2; if (yf(tt) > 0) lo = tt; else hi = tt; }
      var tl = (lo + hi) / 2; Rk = xf(tl); xa = v0 * co / k; vl = g / k;
      for (i = 0; i <= n; i++) { tt = tl * i / n; pr.push([xf(tt) / X, yf(tt) / X]); }
    } else pr = pv;
    sg.set([ps]); tv.set([pv]); tr.set(k > 0 ? [pr] : []);
    asi.set(xa !== null && xa / X < 1.1 ? [[[xa / X, 0], [xa / X, 0.6]]] : []);
    var L = 0.22; aV.poner([0, 0], [L * co, L * s]);
    gL.mover(Rv / X, 0); gR.mover(Rk / X, 0);
    gR.visible = k > 0;
    eV.ancla('r'); eV.mover(L * co - 0.012, L * s + 0.02);
    eR.mover(Rk / X * 0.5 + 0.01, -0.045); eR.ver(k > 0);
    eS.mover(0.66, 0.42);
    var aIzq = xa !== null && xa / X > 0.8; eA.ancla(aIzq ? 'r' : 'l'); eA.mover(xa !== null ? xa / X + (aIzq ? -0.012 : 0.012) : 0, 0.55); eA.ver(xa !== null && xa / X < 1.1);
    eVac.mover(Rv / X - 0.05, 0.05); eVac.ver(k > 0 && Rv / X - Rk / X > 0.12);
    lA(f2(Rv) + ' m   (altura máxima ' + f2(hv) + ' m)');
    lR(k > 0 ? f2(Rk) + ' m   (' + f1(100 * Rk / Rv) + ' % del alcance en el vacío)' : 'k = 0: es el alcance del vacío');
    lS(f2(X / 2) + ' m   y   ' + f2(X) + ' m');
    lAs(k > 0 ? 'x = ' + f2(xa) + ' m   y   ' + f1(vl) + ' m/s' : 'k = 0: no hay asíntota ni velocidad límite');
  }
  c.slider('Ángulo de lanzamiento α (°)', 5, 85, 1, al, function (v) { al = v; calc(); }, function (v) { return Math.round(v) + '°'; });
  c.slider('Rapidez inicial v₀ (m/s)', 8, 40, 1, v0, function (v) { v0 = v; calc(); }, function (v) { return f1(v) + ' m/s'; });
  c.slider('Coeficiente de resistencia k (s⁻¹)', 0, 1, 0.05, k, function (v) { k = v; calc(); }, function (v) { return v === 0 ? '0 (vacío)' : f2(v).replace(',00', ',0') + ' s⁻¹'; });
  c.leyenda([['var(--U)', 'trayectoria con resistencia', 'linea'], ['var(--E)', 'parábola del vacío (a trazos)', 'linea'], ['var(--A)', 'parábola de seguridad (solo en el vacío)', 'linea'], ['var(--X)', 'v₀ y asíntota vertical', 'linea']]);
  c.alCambiarTema(function (pp) {
    P = pp; c.renderer.setClearColor(pp.bg);
    if (!listo) return;
    ej.material.color.set(pp.mut); sg.material.color.set(pp.A); asi.material.color.set(pp.L); tv.material.color.set(pp.E); tr.material.color.set(pp.S);
    aV.material.color.set(pp.L); gL.material.color.set(pp.fg); gR.material.color.set(pp.S); calc();
  });
  nuevo(); listo = true; calc();
});
