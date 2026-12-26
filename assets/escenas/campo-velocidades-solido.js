/* Campo de velocidades de un sólido con eje instantáneo y deslizamiento (tema 2, §1.11-1.15). 3D.
   Movimiento helicoidal de un cubo de lado 1,4 m: gira con ω alrededor de un eje vertical (el eje instantáneo) que pasa por (a, 0) y,
   a la vez, desliza v_d a lo largo de él. Con P = (x, y, z) la posición actual de un punto del sólido:
       v_P = v_d k + Ω × (P − A) = (−ω y, ω (x − a), v_d),     Ω = ω k      (se comprueba con sympy en pruebas/numerico/t02.py).
   La proyección de v_P sobre Ω/|Ω| vale v_d en todos los puntos (segundo invariante): es la velocidad de deslizamiento.
   Ejemplo del pie de la figura: ω = 1,2 rad/s, v_d = 0,5 m/s, a = 0,8 m  ⇒  |v_G| = √((ωa)² + v_d²) = 1,08 m/s. */
Interactivos.registrar('campo-velocidades-solido', function (c) {
  var T = c.THREE, H = c.H, P = c.colores(), S = 0.7, K = 0.42, ZC = 2;
  var w = 1.2, vd = 0.5, a = 0.8, t = 0, listo = false;
  var suelo, eje, tray, cubo, bolas = [], fl = [], fO, fD;
  var base = [[-S, -S, -S], [S, -S, -S], [S, S, -S], [-S, S, -S], [-S, -S, S], [S, -S, S], [S, S, S], [-S, S, S], [0, 0, 0]];
  var aristas = [[0, 1], [1, 2], [2, 3], [3, 0], [4, 5], [5, 6], [6, 7], [7, 4], [0, 4], [1, 5], [2, 6], [3, 7]];
  var lO = c.lectura('Rotación instantánea Ω'), lG = c.lectura('Velocidad del centro G'), lV = c.lectura('Velocidad del vértice marcado (bola grande)'),
      lI = c.lectura('Proyección de v sobre Ω (en G y en el vértice)');
  var fm = function (x, d) { return (Math.round(x * 100) / 100).toFixed(d === undefined ? 2 : d).replace('-', '−').replace('.', ','); };

  function pos(p0, tt) {                 // posición actual de un punto del sólido (movimiento helicoidal)
    var f = w * tt, co = Math.cos(f), s = Math.sin(f), dx = p0[0] - a, dy = p0[1];
    return [a + co * dx - s * dy, s * dx + co * dy, p0[2] + vd * (tt - ZC)];
  }
  function vel(p) { return [-w * p[1], w * (p[0] - a), vd]; }      // v = v_d k + Ω × (P − A)

  function nuevo() {
    suelo = new T.GridHelper(6, 6, P.mut, P.bd); suelo.rotation.x = Math.PI / 2; suelo.position.z = -2.6; c.scene.add(suelo);
    eje = H.tubo(T, [], 0.022, P.A); tray = H.tubo(T, [], 0.012, P.mut); c.scene.add(eje, tray);
    var g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(new Float32Array(aristas.length * 6), 3));
    cubo = new T.LineSegments(g, new T.LineBasicMaterial({ color: P.fg })); c.scene.add(cubo);
    base.forEach(function (_, i) {
      var b = new T.Mesh(new T.SphereGeometry(i === 8 ? 0.07 : (i === 0 ? 0.075 : 0.045), 14, 10), new T.MeshBasicMaterial({ color: i === 8 ? P.acc : (i === 0 ? P.W : P.fg) })); c.scene.add(b); bolas.push(b);
      var f = H.flecha(T, P.L, 0.016); c.scene.add(f); fl.push(f);
    });
    fO = H.flecha(T, P.E, 0.03); fD = H.flecha(T, P.S, 0.03); c.scene.add(fO, fD);
    c.camera.position.set(5.6, -6.2, 3.2); c.controls.target.set(0.4, 0, 0); c.controls.update();
  }
  function calc() {
    var p = base.map(function (b) { return pos(b, t); }), i, k, arr = cubo.geometry.attributes.position.array;
    aristas.forEach(function (e, j) { for (k = 0; k < 3; k++) { arr[6 * j + k] = p[e[0]][k]; arr[6 * j + 3 + k] = p[e[1]][k]; } });
    cubo.geometry.attributes.position.needsUpdate = true;
    for (i = 0; i < p.length; i++) {
      var v = vel(p[i]); bolas[i].position.set(p[i][0], p[i][1], p[i][2]);
      fl[i].poner(p[i], [p[i][0] + K * v[0], p[i][1] + K * v[1], p[i][2] + K * v[2]]);
    }
    var hayEje = w > 0.005;           // con ω = 0 no hay eje instantáneo: traslación pura
    eje.visible = hayEje;
    eje.set([[a, 0, -2.6], [a, 0, 2.9]]);
    var tp = [], n;
    for (n = 0; n <= 40; n++) { var q = pos(base[8], 4 * n / 40); tp.push(q); }
    tray.set(tp);
    fO.poner([a, 0, 2.2], [a, 0, 2.2 + 0.4 * w]);
    fD.poner([a + 0.12, 0, 0], [a + 0.12, 0, 0.9 * vd]);
    fO.visible = fO.visible && hayEje; fD.visible = fD.visible && hayEje;
    var vG = vel(p[8]), v0 = vel(p[0]), mod = function (u) { return Math.sqrt(u[0] * u[0] + u[1] * u[1] + u[2] * u[2]); };
    lO(w > 0.005 ? fm(w) + ' rad/s, vertical (sobre el eje instantáneo)' : '0: traslación pura');
    lG(fm(mod(vG)) + ' m/s');
    lV(fm(mod(v0)) + ' m/s');
    lI(w > 0.005 ? fm(vG[2]) + ' m/s  y  ' + fm(v0[2]) + ' m/s   (= vd, la velocidad de deslizamiento)' : 'sin Ω no hay proyección: todas las velocidades son iguales (' + fm(vd) + ' m/s)');
  }
  nuevo(); listo = true;
  c.slider('Rotación ω (rad/s)', 0, 2, 0.05, w, function (v) { w = v; if (listo) calc(); }, function (v) { return fm(v); });
  c.slider('Deslizamiento vd (m/s)', -1, 1, 0.05, vd, function (v) { vd = v; if (listo) calc(); }, function (v) { return fm(v); });
  c.slider('Distancia del eje al centro a (m)', 0, 1.5, 0.05, a, function (v) { a = v; if (listo) calc(); }, function (v) { return fm(v); });
  c.reproductor({ max: 4, valor: t, paso: 0.02, vel: 0.8, ciclico: true, etiqueta: 'Tiempo', fmt: function (v) { return fm(v, 1) + ' s'; }, cb: function (v) { t = v; if (listo) calc(); } });
  c.leyenda([['var(--A)', 'eje instantáneo (vertical)', 'linea'], ['var(--X)', 'velocidad v de cada punto', 'linea'], ['var(--E)', 'Ω (rotación)', 'linea'], ['var(--U)', 'vd (deslizamiento, sobre el eje)', 'linea'], ['var(--mut)', 'camino del centro G', 'linea'], ['var(--warn-b)', 'vértice marcado', 'punto']]);
  c.alCambiarTema(function (q) {
    P = q; c.renderer.setClearColor(q.bg);
    if (!listo) return;
    c.scene.remove(suelo); suelo.geometry.dispose(); suelo = new T.GridHelper(6, 6, q.mut, q.bd); suelo.rotation.x = Math.PI / 2; suelo.position.z = -2.6; c.scene.add(suelo);
    eje.material.color.set(q.A); tray.material.color.set(q.mut); cubo.material.color.set(q.fg);
    bolas.forEach(function (b, i) { b.material.color.set(i === 8 ? q.acc : (i === 0 ? q.W : q.fg)); });
    fl.forEach(function (f) { f.userData.eje.material.color.set(q.L); f.userData.cono.material.color.set(q.L); });
    [[fO, q.E], [fD, q.S]].forEach(function (e) { e[0].userData.eje.material.color.set(e[1]); e[0].userData.cono.material.color.set(e[1]); });
  });
  calc();
});
