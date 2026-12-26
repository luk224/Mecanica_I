"""Tema 3 (cinemática del movimiento relativo): resultados recalculados con sympy a partir de los datos del enunciado,
y dónde deben aparecer en la página.

x1 = Examen Junio 2024 (1ª semana) P-2 (= U Ejercicio 2.3, p. 81; sol. pp. 87-88)
x2 = Examen Junio 2012 (2ª semana) P-3, Septiembre 2016 (ordinaria) P-2, Junio 2018 (2ª semana) P-3 y Septiembre 2025 (ordinaria) P-2
x3 = Examen Junio 2012 (1ª semana) P-2 y Septiembre 2019 (ordinaria) P-2 (= U Ejercicio 2.2, p. 81; sol. pp. 85-87)
x4 = Examen Junio 2013 (2ª semana) P-2 y Septiembre 2024 (ordinaria) P-3
e1 = Examen Septiembre 2024 (ordinaria) P-2 y Septiembre 2010 (ordinaria) P-3 (= U Ejercicio 2.1, p. 81; sol. pp. 83-85);  e4 = U Ejercicio 2.4 (p. 81; sol. pp. 88-90);  e5 = U Ejercicio 2.5 (p. 82; sol. pp. 90-92)
Cada aceleración se calcula de dos formas: con a = a_arr + a_r + a_c y derivando dos veces la posición absoluta.
Los resultados simbólicos se comprueban con assert al cargar el módulo; los signos no se registran (se registran módulos).
"""
import sympy as sp

V = lambda *a: sp.Matrix(a)
I, J, K = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)
O = V(0, 0, 0)
t = sp.symbols('t', real=True)
W, R, L, v = sp.symbols('omega R L v', positive=True)
S2, S3 = sp.sqrt(2), sp.sqrt(3)


def _cero(e):
    """True si el escalar o todas las componentes de la matriz se simplifican a 0."""
    if isinstance(e, sp.MatrixBase):
        return all(sp.simplify(k) == 0 for k in e)
    return sp.simplify(e) == 0


def Rz(a):
    return sp.Matrix([[sp.cos(a), -sp.sin(a), 0], [sp.sin(a), sp.cos(a), 0], [0, 0, 1]])


def relativo(om, r, vr, ar, al=O, ao=O):
    """(a_arr, a_r, a_c, a) con las componentes en los ejes móviles."""
    arr = ao + al.cross(r) + om.cross(om.cross(r))
    cor = 2 * om.cross(vr)
    return arr, ar, cor, arr + ar + cor


def directa(giro, r_movil, t0=0):
    """Velocidad y aceleración absolutas derivando R(t) = giro(t)·r(t), pasadas a los ejes móviles en t0."""
    X = giro * r_movil
    G = giro.subs(t, t0).T
    return G * sp.diff(X, t).subs(t, t0), G * sp.diff(X, t, 2).subs(t, t0)


# ---------------------------------------------------------------------------------------------------
# x1 · disco con W k; punto por el borde en sentido contrario (-u_t) y después por un radio hacia dentro (-u_r)
ph = -v * t / R
b1 = R * V(sp.cos(ph), sp.sin(ph), 0)
a1arr, a1r, a1c, a1 = relativo(W * K, b1.subs(t, 0), sp.diff(b1, t).subs(t, 0), sp.diff(b1, t, 2).subs(t, 0))
assert _cero(a1arr + W**2 * R * I) and _cero(a1r + v**2 / R * I) and _cero(a1c - 2 * W * v * I)
assert _cero(a1 + (v - W * R)**2 / R * I) and _cero(a1 - directa(Rz(W * t), b1)[1])
rr = sp.symbols('r', positive=True)                                           # distancia al centro en ese instante
b1b = (rr - v * t) * I
a1b = relativo(W * K, rr * I, -v * I, O)
assert _cero(a1b[2] + 2 * W * v * J) and _cero(a1b[3] + W**2 * rr * I + 2 * W * v * J)
assert _cero(a1b[3] - directa(Rz(W * t), b1b)[1])
m1b = W * sp.sqrt(W**2 * rr**2 + 4 * v**2)
assert _cero(a1b[3].dot(a1b[3]) - m1b**2)

# ---------------------------------------------------------------------------------------------------
# x2 · triángulo O(0,0) B(L,0) A(L/2, √3L/2) que gira con W k alrededor de A; punto con v i por OB
A, B = V(L / 2, S3 * L / 2, 0), V(L, 0, 0)
va2 = (W * K).cross(B - A); v2 = va2 + v * I
assert _cero(va2 - W * L * V(S3 / 2, sp.Rational(1, 2), 0)) and _cero(va2.norm() - W * L)
assert _cero(v2.dot(v2) - (v**2 + W**2 * L**2 + S3 * v * W * L))
a2arr, _, a2c, a2 = relativo(W * K, B - A, v * I, O)
assert _cero(a2arr - W**2 * (A - B)) and _cero(a2c - 2 * W * v * J)
assert _cero(a2 - V(-W**2 * L / 2, S3 / 2 * W**2 * L + 2 * W * v, 0))
m2a = W * sp.sqrt(W**2 * L**2 + 4 * v**2 + 2 * S3 * W * L * v)
assert _cero(a2.dot(a2) - m2a**2)
d2 = directa(Rz(W * t), v * t * I - A, L / v)                                 # sale de O en t = 0 y llega a B en t = L/v
assert _cero(d2[0] - v2) and _cero(d2[1] - a2)
al2, dv2 = sp.symbols('alpha vdot', real=True)                                # si ω o v no fuesen constantes
g2 = relativo(W * K, B - A, v * I, dv2 * I, al=al2 * K)[3]
assert _cero(g2 - a2 - dv2 * I - al2 * L * V(S3 / 2, sp.Rational(1, 2), 0))

# ---------------------------------------------------------------------------------------------------
# x3 · X = X0 + V t en el eje fijo OX, vista desde ejes que giran W k
Vv, X0 = sp.symbols('V X_0', positive=True)
X = X0 + Vv * t
p3 = sp.simplify(Rz(W * t).T * (X * I))
assert _cero(p3 - X * V(sp.cos(W * t), -sp.sin(W * t), 0))
th = -W * t
ur, ut = V(sp.cos(th), sp.sin(th), 0), V(-sp.sin(th), sp.cos(th), 0)
assert _cero(X - (X0 - Vv / W * th)) and _cero(p3 - X * ur)                   # espiral r = X0 - (V/ω) θ
vr3, ar3 = sp.diff(p3, t), sp.diff(p3, t, 2)
c3, s3 = sp.cos(W * t), sp.sin(W * t)
assert _cero(vr3 - V(Vv * c3 - W * X * s3, -Vv * s3 - W * X * c3, 0))
assert _cero(ar3 - V(-2 * Vv * W * s3 - W**2 * X * c3, -2 * Vv * W * c3 + W**2 * X * s3, 0))
assert _cero(vr3 - (Vv * ur - W * X * ut)) and _cero(ar3 - (-W**2 * X * ur - 2 * W * Vv * ut))
mv3, ma3 = sp.sqrt(Vv**2 + W**2 * X**2), W * sp.sqrt(4 * Vv**2 + W**2 * X**2)
assert _cero(vr3.dot(vr3) - mv3**2) and _cero(ar3.dot(ar3) - ma3**2)
assert _cero(relativo(W * K, p3, vr3, ar3)[3])                                # la absoluta es nula

# ---------------------------------------------------------------------------------------------------
# x4 · ejes en el centro del reloj: i Este, j Norte, k vertical; latitud 45º; manilla hacia el Este (12 al Norte)
wm = sp.symbols('omega_m', positive=True)
om4 = W * V(0, S2 / 2, S2 / 2)
rho = R * K + L * I                                                           # desde el centro de la Tierra
vr4 = (-wm * K).cross(L * I); ar4 = (-wm * K).cross(vr4)
assert _cero(vr4 + wm * L * J) and _cero(ar4 + wm**2 * L * I)
a4arr, _, a4c, a4 = relativo(om4, rho, vr4, ar4)
assert _cero(a4arr - W**2 * V(-L, R / 2, -R / 2)) and _cero(a4c - S2 * W * wm * L * I)
# mismo arrastre con origen móvil en el centro del reloj: a_o + ω×(ω×r)
assert _cero(om4.cross(om4.cross(R * K)) + om4.cross(om4.cross(L * I)) - a4arr)
dos = {wm: 2 * W}                                                             # 12 h frente a 24 h
assert _cero(ar4.subs(dos) + 4 * W**2 * L * I) and _cero(a4c.subs(dos) - 2 * S2 * W**2 * L * I)
a4n = a4.subs(dos)
assert _cero(a4n - W**2 * V(-(5 - 2 * S2) * L, R / 2, -R / 2))
assert _cero(a4n.dot(a4n) - W**4 * ((33 - 20 * S2) * L**2 + R**2 / 2))
# derivación directa: giro finito alrededor del eje terrestre (Rodrigues)
u4 = om4 / W
U4 = sp.Matrix([[0, -u4[2], u4[1]], [u4[2], 0, -u4[0]], [-u4[1], u4[0], 0]])
G4 = sp.eye(3) + sp.sin(W * t) * U4 + (1 - sp.cos(W * t)) * U4 * U4
assert _cero(directa(G4, R * K + L * V(sp.cos(wm * t), -sp.sin(wm * t), 0))[1] - a4)
# manilla en una dirección horizontal cualquiera (ángulo be desde el Este hacia el Norte)
be = sp.symbols('beta', real=True)
rb = L * V(sp.cos(be), sp.sin(be), 0)
cb = 2 * om4.cross((-2 * W * K).cross(rb))
assert _cero(cb - 2 * S2 * W**2 * L * V(sp.cos(be), sp.sin(be), -sp.sin(be)))

# x4 · con las 12 al Sur la manilla de las 3 apunta al Oeste: solo cambia el signo de los términos en i
rS = -L * I
vrS = (-2 * W * K).cross(rS); arS = (-2 * W * K).cross(vrS)
aSarr, _, aSc, aS = relativo(om4, R * K + rS, vrS, arS)
assert _cero(arS - 4 * W**2 * L * I) and _cero(aSc + 2 * S2 * W**2 * L * I)
assert _cero(aSarr - W**2 * V(L, R / 2, -R / 2))
# x2 · si A estuviera por debajo de OX: A' = (L/2, -√3L/2)
A_ = V(L / 2, -S3 * L / 2, 0)
vaB = (W * K).cross(B - A_)
assert _cero(vaB - V(-S3 / 2 * W * L, W * L / 2, 0))
assert _cero(vaB + v * I - V(v - S3 / 2 * W * L, W * L / 2, 0))
aB = relativo(W * K, B - A_, v * I, O)[3]
assert _cero(aB - V(-W**2 * L / 2, 2 * W * v - S3 / 2 * W**2 * L, 0))
# sección 5 · efecto de cada componente de la rotación terrestre
Ow, lam, alf, Vv5 = sp.symbols('Omega lambda alpha V5', positive=True)
vr5 = Vv5 * V(sp.cos(alf), sp.sin(alf), 0)
assert _cero(2 * (Ow * sp.cos(lam) * J).cross(vr5) + 2 * Ow * sp.cos(lam) * Vv5 * sp.cos(alf) * K)
assert _cero(2 * (Ow * sp.sin(lam) * K).cross(vr5) - 2 * Ow * sp.sin(lam) * Vv5 * V(-sp.sin(alf), sp.cos(alf), 0))

# ---------------------------------------------------------------------------------------------------
# e1 · tubo: r'' - ω² r = 0, r(0) = l/2, r'(0) = 0
r1 = L / 2 * sp.cosh(W * t)
assert _cero(sp.diff(r1, t, 2) - W**2 * r1) and r1.subs(t, 0) == L / 2 and sp.diff(r1, t).subs(t, 0) == 0
tau = sp.log(2 + S3) / W
assert _cero((r1.subs(t, tau) - L).rewrite(sp.exp))
vs = sp.diff(r1, t).subs(t, tau)
assert _cero((vs - S3 / 2 * W * L).rewrite(sp.exp))
vabs1 = sp.sqrt((S3 / 2 * W * L)**2 + (W * L)**2)
assert _cero(vabs1 - sp.sqrt(7) / 2 * W * L)
ve1, ae1 = directa(Rz(W * t), r1 * I, t)
assert _cero(ve1 - V(sp.diff(r1, t), W * r1, 0)) and _cero(ae1[0])            # sin aceleración absoluta radial

# ---------------------------------------------------------------------------------------------------
# e4 · placa W k; circunferencia de radio R/2 y centro (R,0,0), recorrida en sentido antihorario con v
q = lambda f: V(R, 0, 0) + R / 2 * V(sp.cos(f + 2 * v * t / R), sp.sin(f + 2 * v * t / R), 0)
aP = []
for f in (sp.pi, 0):                                                          # P1 (próximo), P2 (alejado)
    p = q(f)
    a_ = relativo(W * K, p.subs(t, 0), sp.diff(p, t).subs(t, 0), sp.diff(p, t, 2).subs(t, 0))
    assert _cero(a_[3] - directa(Rz(W * t), p)[1])
    aP.append(a_[3])
assert _cero(aP[0] - (-W**2 * R / 2 + 2 * v**2 / R + 2 * W * v) * I)
assert _cero(aP[1] + (3 * W**2 * R / 2 + 2 * v**2 / R + 2 * W * v) * I)
vv = sp.symbols('vv', real=True)
raices = sp.solve(aP[0][0].subs(v, vv), vv)
v4 = [k for k in raices if (k / (W * R)).simplify() > 0]
assert len(raices) == 2 and len(v4) == 1                                      # solo una tiene el sentido de la placa
v4 = v4[0]
assert _cero(v4 - W * R * (S2 - 1) / 2)
assert _cero(aP[1].subs(v, v4) + 2 * W**2 * R * I)                            # con esa v, a(P2) = -2 ω² R i

# ---------------------------------------------------------------------------------------------------
# e5 · avión: ejes móviles u_R = i, u_t = j (marcha), k; arrastre Om k; hélice -w j (antihoraria vista desde detrás)
Om, w5, r5 = sp.symbols('Omega w r_h', positive=True)
hel = lambda f: V(R, 0, 0) + r5 * V(sp.cos(f + w5 * t), 0, sp.sin(f + w5 * t))
a5 = []
for f in (0, sp.pi / 2):                                                      # B (derecho), C (superior)
    p = hel(f)
    vrel = sp.diff(p, t).subs(t, 0)
    assert _cero(vrel - (-w5 * J).cross((p - R * I).subs(t, 0)))
    a_ = relativo(Om * K, p.subs(t, 0), vrel, sp.diff(p, t, 2).subs(t, 0))
    assert _cero(a_[3] - directa(Rz(Om * t), p)[1])
    a5.append(a_)
assert _cero(a5[0][2]) and _cero(a5[0][3] + (Om**2 * (R + r5) + w5**2 * r5) * I)
assert _cero(a5[1][3] + V(Om**2 * R, 2 * Om * w5 * r5, w5**2 * r5))
n = sp.symbols('n', positive=True)
sub5 = {Om: v / R, w5: sp.pi * n / 30}
mC = sp.sqrt(v**4 / R**2 + sp.pi**2 * n**2 * r5**2 / 900 * (4 * v**2 / R**2 + sp.pi**2 * n**2 / 900))
assert _cero((a5[1][3].dot(a5[1][3])).subs(sub5) - mC**2)

# ---------------------------------------------------------------------------------------------------
# ejemplos propios de la teoría, del interactivo y de «Encuentra el error»
# carrusel: ω = 2, r = 3, v_r = 1,5 (radial)
c_om, c_r, c_vr = 2, 3, sp.Rational(3, 2)
car = relativo(c_om * K, c_r * I, c_vr * I, O)
assert _cero(car[0] + c_om**2 * c_r * I) and _cero(car[2] - 2 * c_om * c_vr * J)
vcar = c_om * K.cross(c_r * I) + c_vr * I
assert vcar.norm() ** 2 == 36 + sp.Rational(9, 4) and car[3].norm() ** 2 == 144 + 36
# borde: R = 3, v = 1 (contra el giro, ω = 2): módulo (ωR + v)²/R si el sentido es el del giro
rb_, vb_, ob_ = 3, 1, 2
ab_ = relativo(ob_ * K, rb_ * I, vb_ * J, -sp.Rational(vb_**2, rb_) * I)
assert _cero(ab_[2] - 2 * ob_ * vb_ * (-I)) and _cero(ab_[3] + (ob_ * rb_ + vb_)**2 / rb_ * I)
# polares: r = 2, ṙ = 1, θ̇ = 3
rp, rdp, thp = 2, 1, 3
ap = relativo(thp * K, rp * I, rdp * I, O)
assert _cero(ap[3] - V(-rp * thp**2, 2 * rdp * thp, 0)) and sp.sqrt(18**2 + 6**2) == sp.sqrt(360)
# test: ω = 3, r = 2, v_r = 1 → |v| = √37
assert (3 * K.cross(2 * I) + I).norm() ** 2 == 37
# interactivo: ω = 1,2, v_r = 0,4, r0 = 0,15, t = 2
wi, vi, r0i, ti = sp.Rational(6, 5), sp.Rational(2, 5), sp.Rational(3, 20), 2
ri = r0i + vi * ti
ai = relativo(wi * K, ri * I, vi * I, O)
assert ri == sp.Rational(19, 20) and _cero(ai[3] - V(-wi**2 * ri, 2 * wi * vi, 0))
# avión hacia el norte a 45º: |a_c| = 2 Ω sen λ v
Om_T = sp.Float('7.29e-5')
# P1: tren a 45º N, v = 30 m/s
om_p = Om_T * V(0, S2 / 2, S2 / 2)
acE = 2 * om_p.cross(30 * I)
acN = 2 * om_p.cross(30 * J)
assert _cero(acE[0]) and abs(acE[1] + acE[2]) < 1e-15 and abs(acE[1] - S2 * Om_T * 30) < 1e-15
assert abs(acN[0] + S2 * Om_T * 30) < 1e-15 and abs(acN[1]) < 1e-15 and abs(acN[2]) < 1e-15
# encuentra el error 4: ω² R y ω² R cos 45º con ω = 2π/86400
wE = 2 * sp.pi / 86400


def comprobaciones(c):
    """c(ejercicio, descripcion, valor, decimales) registra una comprobación."""
    q_ = sp.Rational
    # x1: ejemplo R = 0,5 m, ω = 4 rad/s, v = 0,8 m/s
    n1 = {R: q_(1, 2), rr: q_(1, 2), W: 4, v: q_(4, 5)}
    c('x1', 'a_r = 1,28 m/s²', a1r.subs(n1).norm(), 2)
    c('x1', 'a_c = 6,4 m/s²', a1c.subs(n1).norm(), 1)
    c('x1', 'a) |a| = 2,88 m/s²', a1.subs(n1).norm(), 2)
    c('x1', 'b) |a| = 10,24 m/s²', a1b[3].subs(n1).norm(), 2)
    # x2: ejemplo L = 0,5 m, ω = 2 rad/s, v = 0,3 m/s
    n2 = {L: q_(1, 2), W: 2, v: q_(3, 10)}
    c('x2', 'v_x = 1,166 m/s', v2[0].subs(n2), 3)
    c('x2', '|v| = 1,269 m/s', v2.subs(n2).norm(), 3)
    c('x2', 'a_c = 1,2 m/s²', a2c.subs(n2).norm(), 1)
    c('x2', 'a_y = 2,932 m/s²', a2[1].subs(n2), 3)
    c('x2', '|a| = 3,098 m/s²', a2.subs(n2).norm(), 3)
    # x3: ejemplo V = 3 m/s, X0 = 1 m, ω = 2 rad/s, t = 1 s (r = 4 m)
    n3 = {Vv: 3, X0: 1, W: 2, t: 1}
    c('x3', '|v_r| = √73 ≈ 8,54 m/s', mv3.subs(n3), 2)
    c('x3', '|a_r| = 20 m/s²', ma3.subs(n3), 0)
    # x4: factor de L y valor real con R = 6370 km, T = 24 h
    c('x4', '5 − 2√2 ≈ 2,17', 5 - 2 * S2, 2)
    wT = 2 * sp.pi / 86400
    c('x4', '|a_arr| ≈ ω²R/√2 = 0,0238 m/s²', a4arr.subs({L: q_(1, 10), W: wT, R: 6370000}).norm(), 4)
    # e1
    c('e1', 'ωτ = ln(2+√3) ≈ 1,317 rad', sp.log(2 + S3), 3)
    c('e1', 'ángulo girado 75,5º', sp.log(2 + S3) * 180 / sp.pi, 1)
    c('e1', 'v_r = 0,866 ωl', S3 / 2, 3)
    c('e1', '|v| = 1,323 ωl', vabs1.subs({W: 1, L: 1}), 3)
    # e4
    c('e4', 'v = 0,207 ωR', v4.subs({W: 1, R: 1}), 3)
    c('e4', '|a_2| = 2 ω²R', aP[1].subs(v, v4).subs({W: 1, R: 1}).norm(), 0)
    # e5: ejemplo v = 100 m/s, R = 1000 m, r = 1 m, n = 600 rpm
    n5 = {v: 100, R: 1000, r5: 1, n: 600}
    e = lambda M: M.subs(sub5).subs(n5)
    c('e5', 'ω = 62,83 rad/s', (sp.pi * n / 30).subs(n5), 2)
    c('e5', 'a_r = 3947,84 m/s²', e(a5[0][1]).norm(), 2)
    c('e5', '|a_B| = 3957,85 m/s²', e(a5[0][3]).norm(), 2)
    c('e5', 'a_c en C = 12,57 m/s²', e(a5[1][2]).norm(), 2)
    c('e5', '|a_C| = 3947,87 m/s²', e(a5[1][3]).norm(), 2)
    # teoría y ejemplos propios (en la página)
    c('pagina', 'carrusel |v| = 6,18', vcar.norm(), 2)
    c('pagina', 'carrusel |a| = 13,42', car[3].norm(), 2)
    c('pagina', 'borde a = 49/3 = 16,33', (ob_ * rb_ + vb_)**2 / sp.Integer(rb_), 2)
    c('pagina', 'avión: a_c = 0,0103 m/s²', 2 * Om_T * S2 / 2 * 100, 4)
    c('pagina', 'polares |a| = 18,97', sp.sqrt(360), 2)
    c('pagina', 'test |v| = 6,08', sp.sqrt(37), 2)
    c('pagina', 'interactivo r = 0,95', ri, 2)
    c('pagina', 'interactivo a_arr = 1,37', ai[0].norm(), 2)
    c('pagina', 'interactivo a_c = 0,96', ai[2].norm(), 2)
    c('pagina', 'interactivo |a| = 1,67', ai[3].norm(), 2)
    c('pagina', 'geostrófico a 45º 0,0238', wE**2 * 6370000 * sp.cos(sp.pi / 4), 4)
    c('pagina', 'sin cos 0,0337', wE**2 * 6370000, 4)
    c('p1', 'a_c = 3,09e-3', acE[1] * 1000, 2)
    c('p1', '|a_c| = 4,37e-3', acE.norm() * 1000, 2)
    c('p1', 'a_c/g = 3,15e-4', acE[1] / sp.Float('9.81') * 10**4, 2)
