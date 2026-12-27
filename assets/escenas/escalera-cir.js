/* Escalera que resbala: centro instantáneo, base y ruleta (tema 4, U §3.2, p. 100, y §3.4-3.5, pp. 105-107). params: {"dim":2}.
   Varilla AB de longitud L con A en el eje OX y B en el eje OY (ejercicio X4); θ = ángulo OAB, que decrece con θ̇ = −ω (ω > 0, antihorario):
       A = (L cosθ, 0),   B = (0, L senθ),   I = (L cosθ, L senθ),   P (punto medio) = (L/2)(cosθ, senθ).
   Base: x² + y² = L² (circunferencia de centro O).  Ruleta: circunferencia de diámetro AB (centro P, radio L/2), que rueda por dentro de la base.
   Velocidades:  v_A = ω L senθ (hacia +x),  v_B = ω L cosθ (hacia −y),  v_P = ω L/2 (tangente a su circunferencia),  v_s = ω L (de I sobre la base).
   Ejemplo del pie de la figura: L = 2 m, ω = 1 rad/s, θ = 30° ⇒ v_A = 1, v_B = 1,732, v_P = 1, v_s = 2 m/s
   (se comprueba con sympy en pruebas/numerico/t04.py). */
Interactivos.registrar('escalera-cir', function (c) {
  var T = c.THREE, H = c.H, P = c.colores(), L = 2, w = 1, th = 30 * Math.PI / 180, listo = false, W = 0.035, K = 0.5;
  var base, ruleta, varilla, pto, ptoI, ptoP, ptoA, ptoB, traza, fA, fB, fP, fS, lI, lA, lB, lP;
  var lL1 = c.lectura('Ángulo θ y rotación ω'), lL2 = c.lectura('Velocidades de A y de B'), lL3 = c.lectura('Velocidad del punto medio P (ωL/2)'),
      lL4 = c.lectura('Velocidad de sucesión (ωL) y centro instantáneo I');
  var f2 = function (x) { return (Math.round(x * 100) / 100).toFixed(2).replace('-', '−').replace('.', ','); };
  var f0 = function (x) { return String(Math.round(x)).replace('-', '−'); };
  var arco = function (r, a0, a1, n, cx, cy) { var o = [], i; for (i = 0; i <= n; i++) { var a = a0 + (a1 - a0) * i / n; o.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]); } return o; };

  function nuevo() {
    c.vista(-0.6, 2.9, -0.85, 2.55);
    var ejes = H.cinta(T, [[[0, 0], [2.8, 0]], [[0, 0], [0, 2.5]]], P.mut, W * 0.8); c.scene.add(ejes);
    base = H.cinta(T, [arco(L, 0, Math.PI / 2, 60, 0, 0)], P.A, W * 1.4); base.position.z = 0.05; c.scene.add(base);
    ruleta = H.cinta(T, [], P.L, W * 1.2); ruleta.position.z = 0.08; c.scene.add(ruleta);
    traza = H.cinta(T, [arco(L / 2, 0, Math.PI / 2, 40, 0, 0)], P.mut, W * 0.7); traza.position.z = 0.04; c.scene.add(traza);
    varilla = H.cinta(T, [], P.fg, W * 2.6); varilla.position.z = 0.2; c.scene.add(varilla);
    ptoI = H.punto(T, 0, 0, W * 3, P.acc); ptoI.position.z = 0.5; c.scene.add(ptoI);
    ptoP = H.punto(T, 0, 0, W * 2.2, P.fg); ptoP.position.z = 0.5; c.scene.add(ptoP);
    ptoA = H.punto(T, 0, 0, W * 2.2, P.fg); ptoA.position.z = 0.5; c.scene.add(ptoA);
    ptoB = H.punto(T, 0, 0, W * 2.2, P.fg); ptoB.position.z = 0.5; c.scene.add(ptoB);
    fA = H.flecha2D(T, P.E, W * 1.7); fB = H.flecha2D(T, P.E, W * 1.7); fP = H.flecha2D(T, P.W, W * 1.7); fS = H.flecha2D(T, P.acc, W * 1.7);
    [fA, fB, fP, fS].forEach(function (f, k) { f.position.z = 0.3 + 0.01 * k; c.scene.add(f); });
    lI = c.etiqueta('I', 0, 0, 'l'); lA = c.etiqueta('A', 0, 0, 'l'); lB = c.etiqueta('B', 0, 0, 'l'); lP = c.etiqueta('P', 0, 0, 'l');
  }
  function calc() {
    if (!listo) return;
    var C = Math.cos(th), S = Math.sin(th);
    var A = [L * C, 0], B = [0, L * S], I = [L * C, L * S], M = [L * C / 2, L * S / 2];
    var vA = w * L * S, vB = w * L * C, vP = w * L / 2, vs = w * L;
    varilla.set([[A, B]]);
    ruleta.set([arco(L / 2, 0, 2 * Math.PI, 72, M[0], M[1])]);
    ptoI.mover(I[0], I[1]); ptoP.mover(M[0], M[1]); ptoA.mover(A[0], A[1]); ptoB.mover(B[0], B[1]);
    fA.poner(A, [A[0] + K * vA, A[1]]);
    fB.poner(B, [B[0], B[1] - K * vB]);
    fP.poner(M, [M[0] + K * vP * S, M[1] - K * vP * C]);
    fS.poner(I, [I[0] + K * vs * S, I[1] - K * vs * C]);
    lI.mover(I[0] + 0.08, I[1] + 0.1); lA.mover(A[0] + 0.05, A[1] - 0.2); lB.mover(B[0] + 0.1, B[1] + 0.12); lP.mover(M[0] - 0.22, M[1] - 0.12);
    lL1('θ = ' + f0(th * 180 / Math.PI) + '°;  ω = ' + f2(w) + ' rad/s');
    lL2(f2(vA) + ' m/s  y  ' + f2(vB) + ' m/s');
    lL3(f2(vP) + ' m/s  (siempre la misma: P recorre una circunferencia de radio L/2 con ω)');
    lL4(f2(vs) + ' m/s;  I = (' + f2(I[0]) + ';  ' + f2(I[1]) + ') m,  OI = L = ' + f2(L) + ' m');
  }
  nuevo(); listo = true;
  c.slider('Ángulo θ = OAB (grados)', 15, 75, 1, th * 180 / Math.PI, function (v) { th = v * Math.PI / 180; calc(); }, f0);
  c.slider('Rotación de la varilla ω (rad/s)', 0.2, 1, 0.05, w, function (v) { w = v; calc(); }, f2);
  c.slider('Longitud de la varilla L (m)', 1, 2, 0.1, L, function (v) { L = v; base.set([arco(L, 0, Math.PI / 2, 60, 0, 0)]); traza.set([arco(L / 2, 0, Math.PI / 2, 40, 0, 0)]); calc(); }, f2);
  c.leyenda([['var(--fg)', 'varilla AB', 'linea'], ['var(--A)', 'base: circunferencia de radio L', 'linea'], ['var(--X)', 'ruleta: circunferencia de diámetro AB', 'linea'],
             ['var(--mut)', 'trayectoria de P (radio L/2)', 'linea'], ['var(--E)', 'velocidades de A y de B', 'linea'], ['var(--warn-b)', 'velocidad de P', 'linea'], ['var(--acc)', 'velocidad de sucesión de I', 'linea']]);
  c.alCambiarTema(function (q) {
    P = q; c.renderer.setClearColor(q.bg);
    if (!listo) return;
    base.material.color.set(q.A); ruleta.material.color.set(q.L); traza.material.color.set(q.mut); varilla.material.color.set(q.fg);
    ptoI.material.color.set(q.acc); [ptoP, ptoA, ptoB].forEach(function (p) { p.material.color.set(q.fg); });
    fA.material.color.set(q.E); fB.material.color.set(q.E); fP.material.color.set(q.W); fS.material.color.set(q.acc);
  });
  calc();
});
