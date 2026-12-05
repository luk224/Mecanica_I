/* Triedro intrínseco sobre una hélice (tema 1, §1.6 y ejemplo P4). 3D.
   r = (R cos θ, R sen θ, c t), θ = ω t, con R = 1,5 m y ω = 1 rad/s; k = c/(Rω).
   τ = (−sen θ, cos θ, k)/√(1+k²), ν = (−cos θ, −sen θ, 0), b = τ×ν = (k sen θ, −k cos θ, 1)/√(1+k²).
   v = Rω√(1+k²), a_t = 0, a_n = Rω², radio de curvatura ρ = v²/a_n = R(1+k²) (comprobado con sympy).
   La escena sigue al punto en vertical: el punto queda a la altura Zc y la hélice se desplaza. */
Interactivos.registrar('triedro-helice', function (c) {
  var T = c.THREE, H = c.H, R = 1.5, w = 1, Zc = 1.6, L = 1.1, K = 0.55, rad = Math.PI / 180;
  var k = 0.5, th = 0, P = c.colores();
  var suelo, eje, hel, osc, bola, fT, fN, fB, fA;
  var lv = c.lectura('Rapidez v = Rω√(1+k²)'), lat = c.lectura('a_t = dv/dt'), lan = c.lectura('a_n = v²/ρ = Rω²'), lr = c.lectura('Radio de curvatura ρ = R(1+k²)');
  var fm = function (t) { return (Math.round(t * 100) / 100).toString().replace('-', '−').replace('.', ','); };
  function nuevo() {
    suelo = new T.GridHelper(6, 6, P.mut, P.bd); suelo.rotation.x = Math.PI / 2; c.scene.add(suelo);
    eje = H.tubo(T, [[0, 0, -1.4], [0, 0, 4.6]], 0.012, P.mut); c.scene.add(eje);
    hel = H.tubo(T, [], 0.022, P.fg); osc = H.tubo(T, [], 0.01, P.mut); c.scene.add(hel, osc);
    bola = new T.Mesh(new T.SphereGeometry(0.09, 20, 14), new T.MeshStandardMaterial({ color: P.fg })); c.scene.add(bola);
    fT = H.flecha(T, P.S, 0.022); fN = H.flecha(T, P.L, 0.022); fB = H.flecha(T, P.E, 0.022); fA = H.flecha(T, P.W, 0.03);
    c.scene.add(fT, fN, fB, fA);
    c.camera.position.set(5.2, -5.6, 4.0); c.controls.target.set(0, 0, 1.4); c.controls.update();
  }
  function calc() {
    var f = th * rad, s = Math.sin(f), co = Math.cos(f), N = Math.sqrt(1 + k * k), pts = [], i;
    var p = [R * co, R * s, Zc];
    // hélice alrededor del punto (altura relativa al punto), recortada a la caja visible
    for (i = 0; i <= 160; i++) {
      var u = f - 3 * Math.PI + 6 * Math.PI * i / 160, z = Zc + k * R * (u - f);
      if (z > -1.3 && z < 4.5) pts.push([R * Math.cos(u), R * Math.sin(u), z]);
    }
    hel.set(pts); bola.position.set(p[0], p[1], p[2]);
    var tau = [-s / N, co / N, k / N], nu = [-co, -s, 0], b = [k * s / N, -k * co / N, 1 / N];
    var add = function (v, l) { return [p[0] + l * v[0], p[1] + l * v[1], p[2] + l * v[2]]; };
    fT.poner(p, add(tau, L)); fN.poner(p, add(nu, L)); fB.poner(p, add(b, L)); var pa = [p[0], p[1], p[2] - 0.14]; fA.poner(pa, [pa[0] + K * R * w * w * nu[0], pa[1] + K * R * w * w * nu[1], pa[2]]);
    // circunferencia osculatriz: centro C = P + ρν, en el plano (τ, ν)
    var rho = R * (1 + k * k), C = add(nu, rho), cp = [];
    for (i = 0; i <= 72; i++) {
      var al = 2 * Math.PI * i / 72;
      cp.push([C[0] - rho * Math.cos(al) * nu[0] + rho * Math.sin(al) * tau[0], C[1] - rho * Math.cos(al) * nu[1] + rho * Math.sin(al) * tau[1], C[2] - rho * Math.cos(al) * nu[2] + rho * Math.sin(al) * tau[2]]);
    }
    osc.set(cp);
    lv(fm(R * w * N) + ' m/s'); lat('0 (ω constante: rapidez constante)'); lan(fm(R * w * w) + ' m/s² (no depende de k)');
    lr((Math.round(rho * 1000) / 1000).toString().replace('.', ',') + ' m  (R = ' + fm(R) + ' m)');
  }
  nuevo();
  c.slider('Paso relativo k = c/(Rω)', 0, 1.5, 0.05, k, function (v) { k = v; if (fA) calc(); }, function (v) { return fm(v); });
  c.reproductor({ max: 360, valor: th, paso: 1, vel: 45, ciclico: true, etiqueta: 'Ángulo θ = ωt', fmt: function (v) { return Math.round(v) + '°'; }, cb: function (v) { th = v; if (fA) calc(); } });
  c.leyenda([['var(--U)', 'τ tangente', 'linea'], ['var(--X)', 'ν normal (hacia el eje)', 'linea'], ['var(--E)', 'b = τ × ν', 'linea'], ['var(--warn-b)', 'a = a_n ν (a_t = 0; dibujada algo por debajo)', 'linea'], ['var(--mut)', 'circunferencia osculatriz (radio ρ)', 'linea']]);
  c.alCambiarTema(function (q) {
    P = q; c.renderer.setClearColor(q.bg);
    if (!fA) return;
    c.scene.remove(suelo); suelo.geometry.dispose(); suelo = new T.GridHelper(6, 6, q.mut, q.bd); suelo.rotation.x = Math.PI / 2; c.scene.add(suelo);
    eje.material.color.set(q.mut); hel.material.color.set(q.fg); osc.material.color.set(q.mut); bola.material.color.set(q.fg);
    [[fT, q.S], [fN, q.L], [fB, q.E], [fA, q.W]].forEach(function (e) { e[0].userData.eje.material.color.set(e[1]); e[0].userData.cono.material.color.set(e[1]); });
  });
  calc();
});
