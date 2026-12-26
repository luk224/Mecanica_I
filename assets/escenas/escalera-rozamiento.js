/* Escalera apoyada en una pared lisa y en un suelo rugoso, con el cono de rozamiento en el pie (tema 7; U Ejercicio 4.6, p. 188).
   params: {"dim":2}. Pared en x = 0, suelo en y = 0. Escalera AB de longitud L = a + b = 4 m y peso P = 400 N; A apoyado en la pared,
   B en el suelo, α = ángulo con el suelo; G a una distancia b del pie B (y a = L − b de la pared).
   Equilibrio (momentos respecto a B):  N_B = P;   N_A = P b cos α / (L sen α);   R_B = N_A (rozamiento necesario, hacia la pared).
   No desliza si R_B ≤ μ N_B  ⇔  tg α ≥ b / (μ L)  ⇒  α_min = arctg[b / (μ (a + b))].
   Reacción total en B: R = (−R_B, N_B), forma con la vertical el ángulo arctg(R_B / N_B); el cono tiene semiángulo φ = arctg μ.
   Tres fuerzas (P, N_A y R): las tres rectas pasan por D = (x_G, L sen α). Las flechas llevan la misma escala (K = 0,0025 m/N). */
Interactivos.registrar('escalera-rozamiento', function (c) {
  var T = c.THREE, H = c.H, P = c.colores(), rad = Math.PI / 180, L = 4, PESO = 400, K = 0.0025;
  var al = 55, mu = 0.4, b = 1.5, listo = false, w = 0.035;
  var sAl, suelo, pared, hach, escal, conoL, guias, aP, aNA, aNB, aRB, aR, gD, gG;
  var eNA, eNB, eRB, eP, eR, eD, eCono;
  var lNB = c.lectura('Normal del suelo  N(B) = P'), lNA = c.lectura('Normal de la pared  N(A) (momentos respecto a B)'),
      lRB = c.lectura('Rozamiento necesario  R(B) = N(A)'), lMax = c.lectura('Rozamiento máximo  μ N(B)'),
      lMin = c.lectura('Ángulo mínimo  αmín = arctg[b / (μ (a + b))]'), lE = c.lectura('¿Desliza?');
  var f0 = function (x) { return String(Math.round(x)).replace('-', '−'); };
  var f1 = function (x) { return (Math.round(x * 10) / 10).toFixed(1).replace('.', ','); };
  var f2 = function (x) { return x.toFixed(2).replace('.', ','); };

  function nuevo() {
    c.vista(-0.9, 5.9, -0.8, 4.6);
    suelo = H.cinta(T, [[[-0.6, 0], [5.8, 0]]], P.fg, w * 1.3); c.scene.add(suelo);
    pared = H.cinta(T, [[[0, 0], [0, 4.5]]], P.fg, w * 1.3); c.scene.add(pared);
    var hs = [], y, x; for (y = 0.25; y < 4.5; y += 0.3) hs.push([[0, y], [-0.22, y - 0.22]]);
    for (x = 0.3; x < 5.8; x += 0.3) hs.push([[x, 0], [x - 0.22, -0.22]]);
    hach = H.cinta(T, hs, P.mut, w * 0.6); c.scene.add(hach);
    conoL = H.cinta(T, [], P.E, w * 0.9); conoL.position.z = 0.05; c.scene.add(conoL);
    guias = H.cinta(T, [], P.mut, w * 0.6, [0.12, 0.09]); guias.position.z = 0.06; c.scene.add(guias);
    escal = H.cinta(T, [], P.mut, w * 3.2); escal.position.z = 0.1; c.scene.add(escal);
    gG = H.punto(T, 0, 0, w * 2.2, P.fg); gG.position.z = 0.5; c.scene.add(gG);
    gD = H.punto(T, 0, 0, w * 2.2, P.E); gD.position.z = 0.5; c.scene.add(gD);
    aP = H.flecha2D(T, P.A, w * 1.6); aNA = H.flecha2D(T, P.S, w * 1.6); aNB = H.flecha2D(T, P.S, w * 1.6);
    aRB = H.flecha2D(T, P.L, w * 1.6); aR = H.flecha2D(T, P.fg, w * 2.0);
    [aP, aNA, aNB, aRB, aR].forEach(function (a, i) { a.position.z = 0.3 + i * 0.01; c.scene.add(a); });
    eP = c.etiqueta('P', 0, 0, 'l'); eNA = c.etiqueta('N(A)', 0, 0, 'l'); eNB = c.etiqueta('N(B)', 0, 0, 'l');
    eRB = c.etiqueta('R(B)', 0, 0, 'r'); eR = c.etiqueta('R', 0, 0, 'l'); eD = c.etiqueta('D', 0, 0, 'l'); eCono = c.etiqueta('cono (tg φ = μ)', 0, 0, 'l');
  }
  function calc() {
    if (!listo) return;
    var t = al * rad, co = Math.cos(t), si = Math.sin(t), xB = L * co, yA = L * si;
    var xG = xB - b * co, yG = b * si;
    var NB = PESO, NA = PESO * b * co / (L * si), RB = NA, Rmax = mu * NB, desliza = RB > Rmax + 1e-9;
    var amin = Math.atan(b / (mu * L)) / rad, phi = Math.atan(mu), Lc = 2.4;
    escal.set([[[0, yA], [xB, 0]]]);
    conoL.set([[[xB - Lc * Math.sin(phi), Lc * Math.cos(phi)], [xB, 0], [xB + Lc * Math.sin(phi), Lc * Math.cos(phi)]]]);
    guias.set([[[xG, yG], [xG, yA]], [[0, yA], [xG, yA]], [[xB, 0], [xG, yA]]]);
    gG.mover(xG, yG); gD.mover(xG, yA);
    aP.poner([xG, yG], [xG, yG - K * PESO]);
    aNA.poner([0, yA], [K * NA, yA]);
    aNB.poner([xB, 0], [xB, K * NB]);
    aRB.poner([xB, 0], [xB - K * RB, 0]);
    aR.poner([xB, 0], [xB - K * RB, K * NB]);
    aR.material.color.set(desliza ? P.W : P.fg);
    eP.mover(xG + 0.1, yG - K * PESO * 0.6); eNA.mover(0.1, yA - 0.28); eNB.mover(xB + 0.1, K * NB * 0.75);
    eRB.mover(xB - K * RB - 0.08, -0.32); eR.mover(xB + 0.12, K * NB + 0.3); eD.mover(xG + 0.1, yA + 0.15);
    eCono.mover(xB + Lc * Math.sin(phi) + 0.05, Lc * Math.cos(phi));
    eNA.poner('N(A) = ' + f0(NA) + ' N'); eNB.poner('N(B) = ' + f0(NB) + ' N'); eRB.poner('R(B) = ' + f0(RB) + ' N');
    eR.poner(desliza ? 'R fuera del cono: desliza' : 'R dentro del cono');
    lNB(f0(NB) + ' N (no depende del ángulo)');
    lNA(f0(NA) + ' N');
    lRB(f0(RB) + ' N');
    lMax(f0(Rmax) + ' N   (μ = ' + f2(mu) + ')');
    lMin(f1(amin) + '°   (con a = ' + f1(L - b) + ' m, b = ' + f1(b) + ' m)');
    lE(desliza ? 'SÍ: α < αmín, el rozamiento necesario supera μ N(B)' : 'No: α ≥ αmín, R(B) ≤ μ N(B) (equilibrio)');
  }
  sAl = c.slider('Ángulo con el suelo α (°)', 15, 85, 0.1, al, function (v) { al = v; calc(); }, function (v) { return f1(v) + '°'; });
  c.slider('Coeficiente de rozamiento del suelo μ', 0.05, 1, 0.01, mu, function (v) { mu = v; calc(); }, function (v) { return f2(v); });
  c.slider('Distancia b de G al pie (m); a = 4 − b', 0.2, 3.8, 0.05, b, function (v) { b = v; calc(); }, function (v) { return f2(v) + ' m'; });
  c.agarres([
    { titulo: 'Arrastra el extremo alto de la escalera: ángulo α', x: function () { return [0, L * Math.sin(al * rad)]; },
      mover: function (wx, wy) { c.fijar(sAl, Math.asin(Math.max(-1, Math.min(1, wy / L))) / rad); } }
  ]);
  c.leyenda([['var(--mut)', 'escalera', 'linea'], ['var(--A)', 'peso P (en G)', 'linea'], ['var(--U)', 'normales N(A) y N(B)', 'linea'],
             ['var(--X)', 'rozamiento R(B)', 'linea'], ['var(--fg)', 'reacción total en B (roja si sale del cono)', 'linea'], ['var(--E)', 'cono de rozamiento y punto D', 'linea']]);
  c.alCambiarTema(function (p) {
    P = p; c.renderer.setClearColor(p.bg);
    if (!listo) return;
    suelo.material.color.set(p.fg); pared.material.color.set(p.fg); hach.material.color.set(p.mut); conoL.material.color.set(p.E);
    guias.material.color.set(p.mut); escal.material.color.set(p.mut); gG.material.color.set(p.fg); gD.material.color.set(p.E);
    aP.material.color.set(p.A); aNA.material.color.set(p.S); aNB.material.color.set(p.S); aRB.material.color.set(p.L); calc();
  });
  nuevo(); listo = true; calc();
});
