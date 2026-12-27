/* Precesión de un sólido con un punto fijo: conos de Poinsot, polodia y herpolodia (tema 5, §3.12.2 y §3.15). 3D.
   Ángulos de Euler con θ constante: ψ = ψ̇ t, φ = φ̇ t; orientación R = Rz(ψ) Rx(θ) Rz(φ); eje del sólido u = R k = (sen ψ sen θ, −cos ψ sen θ, cos θ).
   Rotación instantánea Ω = ψ̇ k + φ̇ u (suma de la precesión sobre OZ y el giro propio sobre Oz). El eje instantáneo es la recta de Ω.
   Cono fijo: eje OZ, semiángulo β con cos β = |Ω·k|/|Ω|; cono móvil: eje Oz, semiángulo α con cos α = |Ω·u|/|Ω|; se tocan a lo largo de Ω y
   el móvil rueda sin deslizar sobre el fijo: |φ̇| sen α = |ψ̇| sen β (se comprueba con sympy en pruebas/numerico/t05.py).
   Clasificación (U p. 133): progresiva = cono fijo exterior al móvil; retrógrada = fijo interior; se decide por la geometría (α+β=θ' exteriores, α−β=θ' fijo dentro, β−α=θ' móvil dentro), con θ' el ángulo entre los ejes tomados hacia Ω.
   Ejemplo por defecto: θ = 30°, ψ̇ = 3 rad/s, φ̇ = 2 rad/s ⇒ |Ω| = 4,837 rad/s, β = 11,93°, α = 18,07°, α + β = θ (progresiva). */
Interactivos.registrar('precesion-conos', function (c) {
  var T = c.THREE, H = c.H, P = c.colores(), rad = Math.PI / 180, LL = 2.0, KO = 0.34;
  var th = 30, pd = 3, fd = 2, t = 0, listo = false, N = 16, TT = 4 * Math.PI;   // ψ̇ y φ̇ múltiplos de 0,5 ⇒ en TT ambos dan vueltas enteras (el bucle no salta)
  var ejeK, ejeU, eir, aO, aP, aF, anilloF, anilloM, genF, genM, bolaC, bolaM, suelo;
  var lO = c.lectura('Rotación instantánea |Ω| = |ψ̇ k + φ̇ u|'), lB = c.lectura('Semiángulo del cono fijo β (con OZ)'),
      lA = c.lectura('Semiángulo del cono móvil α (con Oz)'), lT = c.lectura('Tipo de movimiento'), lR = c.lectura('Rodadura: |φ̇| sen α  y  |ψ̇| sen β');
  var fm = function (x, d) { return (Math.round(x * Math.pow(10, d)) / Math.pow(10, d)).toFixed(d).replace('-', '−').replace('.', ','); };
  var dot = function (a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; };
  var cross = function (a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; };
  var mul = function (a, s) { return [a[0] * s, a[1] * s, a[2] * s]; };
  var add = function (a, b) { return [a[0] + b[0], a[1] + b[1], a[2] + b[2]]; };
  var norm = function (a) { return Math.sqrt(dot(a, a)); };
  function rz(a, v) { var co = Math.cos(a), s = Math.sin(a); return [co * v[0] - s * v[1], s * v[0] + co * v[1], v[2]]; }
  function rx(a, v) { var co = Math.cos(a), s = Math.sin(a); return [v[0], co * v[1] - s * v[2], s * v[1] + co * v[2]]; }
  function orient(psi, the, phi, v) { return rz(psi, rx(the, rz(phi, v))); }          // R v con R = Rz(ψ) Rx(θ) Rz(φ)
  function cono(ax, sem, giro) {                                                   // puntos del anillo de un cono de eje ax (unitario) y semiángulo sem
    var a = Math.abs(ax[2]) < 0.9 ? [0, 0, 1] : [1, 0, 0], e1 = cross(ax, a), e2;
    e1 = mul(e1, 1 / norm(e1)); e2 = cross(ax, e1);
    return function (g) {
      var q = add(mul(ax, Math.cos(sem)), add(mul(e1, Math.sin(sem) * Math.cos(g + giro)), mul(e2, Math.sin(sem) * Math.sin(g + giro))));
      return mul(q, LL);
    };
  }
  function lineas(lin, f, n, extra) {                                              // generatrices desde O hasta el anillo
    var arr = lin.geometry.attributes.position.array, i;
    for (i = 0; i < n; i++) { var p = f(2 * Math.PI * i / n); arr[6 * i] = 0; arr[6 * i + 1] = 0; arr[6 * i + 2] = 0; arr[6 * i + 3] = p[0]; arr[6 * i + 4] = p[1]; arr[6 * i + 5] = p[2]; }
    lin.geometry.attributes.position.needsUpdate = true;
  }
  function haz(col) {
    var g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(new Float32Array(N * 6), 3));
    return new T.LineSegments(g, new T.LineBasicMaterial({ color: col, transparent: true, opacity: 0.55 }));
  }
  function nuevo() {
    suelo = new T.GridHelper(6, 6, P.mut, P.bd); suelo.rotation.x = Math.PI / 2; suelo.position.z = -0.05; c.scene.add(suelo);
    ejeK = H.tubo(T, [[0, 0, -0.6], [0, 0, 2.6]], 0.012, P.S); ejeU = H.tubo(T, [], 0.012, P.L); eir = H.tubo(T, [], 0.03, P.A);
    anilloF = H.tubo(T, [], 0.022, P.S); anilloM = H.tubo(T, [], 0.022, P.L); genF = haz(P.S); genM = haz(P.L);
    aO = H.flecha(T, P.E, 0.034); aP = H.flecha(T, P.S, 0.022); aF = H.flecha(T, P.L, 0.022);
    bolaC = new T.Mesh(new T.SphereGeometry(0.07, 14, 10), new T.MeshBasicMaterial({ color: P.A }));
    bolaM = new T.Mesh(new T.SphereGeometry(0.06, 14, 10), new T.MeshBasicMaterial({ color: P.fg }));
    var o = new T.Mesh(new T.SphereGeometry(0.06, 14, 10), new T.MeshBasicMaterial({ color: P.fg }));
    c.scene.add(ejeK, ejeU, eir, anilloF, anilloM, genF, genM, aO, aP, aF, bolaC, bolaM, o);
    c.camera.position.set(5.0, -5.6, 3.4); c.controls.target.set(0, 0, 1.1); c.controls.update();
  }
  function calc() {
    var the = th * rad, psi = pd * t, phi = fd * t, K = [0, 0, 1], u = orient(psi, the, phi, K);
    var Om = add(mul(K, pd), mul(u, fd)), m = norm(Om), i, pts;
    var ok = m > 0.02;
    [eir, aO, bolaC, genF, genM, anilloF, anilloM, bolaM].forEach(function (o) { o.visible = ok; });
    aP.poner([0, 0, 0], mul(K, KO * pd)); aF.poner([0, 0, 0], mul(u, KO * fd));
    ejeU.set([mul(u, -0.5), mul(u, 2.6)]);
    if (!ok) { lO('0: no hay eje instantáneo'); lB('—'); lA('—'); lT('—'); lR('—'); return; }
    var d = mul(Om, 1 / m), e1 = dot(d, K) >= 0 ? 1 : -1, d1 = mul(d, e1);            // semirrecta del eje instantáneo en el cono fijo
    var be = Math.acos(Math.min(1, Math.abs(dot(d, K)))), s = dot(u, d1) >= 0 ? 1 : -1, al = Math.acos(Math.min(1, Math.abs(dot(d, u))));
    var aK = K, aU = mul(u, s), tp = Math.acos(Math.max(-1, Math.min(1, dot(aK, aU))));
    eir.set([mul(d1, -1.2), mul(d1, 2.5)]); bolaC.position.set(d1[0] * LL, d1[1] * LL, d1[2] * LL);
    aO.poner([0, 0, 0], mul(Om, KO));
    var fF = cono(aK, be, 0);
    lineas(genF, fF, N); pts = []; for (i = 0; i <= 64; i++) pts.push(fF(2 * Math.PI * i / 64)); anilloF.set(pts);
    // cono móvil: se construye en el sólido (eje s·u) y se orienta con R; la generatriz marcada se mueve con el sólido
    var fM = function (g) { var q = cono([0, 0, s], al, 0)(g); return orient(psi, the, phi, q); };
    lineas(genM, fM, N); pts = []; for (i = 0; i <= 64; i++) pts.push(fM(2 * Math.PI * i / 64)); anilloM.set(pts);
    var q0 = fM(0); bolaM.position.set(q0[0], q0[1], q0[2]);
    var tol = 0.02, tipo;                                                          // tipo por la posición de los conos (U p. 133), no por los signos de ψ̇ y φ̇
    if (be < tol || al < tol) tipo = 'caso límite: Ω va sobre un eje y uno de los conos se reduce a su eje';
    else if (Math.abs(be - Math.PI / 2) < tol) tipo = 'β = 90°: el cono fijo es un plano y el móvil rueda sobre él (caso límite, como X2)';
    else if (Math.abs(be + al - tp) < tol) tipo = 'progresiva (conos exteriores, α + β = ' + fm(tp / rad, 0) + '°)';
    else if (Math.abs(al - be - tp) < tol) tipo = 'retrógrada (cono fijo dentro del móvil, α − β = ' + fm(tp / rad, 0) + '°)';
    else if (Math.abs(be - al - tp) < tol) tipo = 'cono móvil dentro del fijo (β − α = ' + fm(tp / rad, 0) + '°): sin nombre en U';
    else tipo = '—';
    lO(fm(m, 3) + ' rad/s'); lB(fm(be / rad, 2) + '°'); lA(fm(al / rad, 2) + '°'); lT(tipo);
    lR(fm(Math.abs(fd) * Math.sin(al), 3) + '  y  ' + fm(Math.abs(pd) * Math.sin(be), 3) + '  (iguales: arcos iguales)');
  }
  nuevo(); listo = true;
  c.slider('Nutación θ (grados)', 5, 90, 1, th, function (v) { th = v; if (listo) calc(); }, function (v) { return fm(v, 0) + '°'; });
  c.slider('Precesión ψ̇ (rad/s)', -4, 4, 0.5, pd, function (v) { pd = v; if (listo) calc(); }, function (v) { return fm(v, 1); });
  c.slider('Rotación propia φ̇ (rad/s)', -4, 4, 0.5, fd, function (v) { fd = v; if (listo) calc(); }, function (v) { return fm(v, 1); });
  c.reproductor({ max: TT, valor: t, paso: 0.02, vel: 1.2, ciclico: true, etiqueta: 'Tiempo', fmt: function (v) { return fm(v, 1) + ' s'; }, cb: function (v) { t = v; if (listo) calc(); } });
  c.leyenda([['var(--U)', 'precesión ψ̇ y cono fijo (eje OZ)', 'linea'], ['var(--X)', 'rotación propia φ̇ y cono móvil (eje Oz)', 'linea'], ['var(--E)', 'Ω = ψ̇ + φ̇', 'linea'], ['var(--A)', 'eje instantáneo (generatriz de contacto)', 'linea']]);
  c.alCambiarTema(function (q) {
    P = q; c.renderer.setClearColor(q.bg);
    if (!listo) return;
    c.scene.remove(suelo); suelo.geometry.dispose(); suelo = new T.GridHelper(6, 6, q.mut, q.bd); suelo.rotation.x = Math.PI / 2; suelo.position.z = -0.05; c.scene.add(suelo);
    ejeK.material.color.set(q.S); ejeU.material.color.set(q.L); eir.material.color.set(q.A); anilloF.material.color.set(q.S); anilloM.material.color.set(q.L);
    genF.material.color.set(q.S); genM.material.color.set(q.L); bolaC.material.color.set(q.A); bolaM.material.color.set(q.fg);
    [[aO, q.E], [aP, q.S], [aF, q.L]].forEach(function (e) { e[0].userData.eje.material.color.set(e[1]); e[0].userData.cono.material.color.set(e[1]); });
  });
  calc();
});
