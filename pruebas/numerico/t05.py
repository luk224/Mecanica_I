"""Tema 5 (movimiento esférico): resultados recalculados con sympy a partir de los datos del enunciado,
y dónde deben aparecer en la página.

x1 = Examen Septiembre 2014 (reserva) P-3 y Junio 2024 (2ª semana) P-2 (= U Ejercicio 3.4, p. 134; sol. pp. 140-142)
x2 = Examen Septiembre 2011 (ordinaria) P-2, Septiembre 2017 (ordinaria) P-2 y Septiembre 2018 (ordinaria) P-3
     (= U Ejercicio 3.5, pp. 134-135; sol. pp. 142-144)
x3 = Examen Junio 2026 (2ª semana) P-3
x4 = Examen Junio 2017 (1ª semana) P-2
p1 = ejemplo propio: precesión progresiva y retrógrada, conos de Poinsot
p2 = ejemplo propio: aceleraciones en el cono de x2
Cada velocidad se obtiene de dos formas: componiendo rotaciones (Ω × OP) y derivando la posición absoluta.
Los resultados simbólicos se comprueban con assert al cargar el módulo.
"""
import pathlib

import sympy as sp

V = lambda *a: sp.Matrix(a)
I, J, K = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)
O = V(0, 0, 0)
t = sp.symbols('t', real=True)
W, R, r, l, v = sp.symbols('omega R r l v', positive=True)
al = sp.symbols('alpha', real=True)
q_, s2 = sp.Rational, sp.sqrt(2)


def _cero(e):
    """True si el escalar o todas las componentes de la matriz se simplifican a 0."""
    if isinstance(e, sp.MatrixBase):
        return all(_cero(k) for k in e)
    return sp.simplify(e) == 0 or sp.simplify(sp.expand_trig(sp.simplify(e))) == 0


def rot(u, a):
    """Matriz de giro de ángulo a alrededor del vector unitario u (Rodrigues)."""
    U = sp.Matrix([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    return sp.eye(3) + sp.sin(a) * U + (1 - sp.cos(a)) * U * U


def vee(M):
    """Vector rotación de la matriz antisimétrica M = Ṙ Rᵀ."""
    assert _cero(M + M.T)
    return V(M[2, 1], M[0, 2], M[1, 0])


def precesion(wz, u, giro, P0):
    """(v, a) en t = 0, derivando la posición absoluta del punto P0 (origen en el punto fijo) de un sólido
    que gira `giro` alrededor de su eje u mientras el eje gira wz alrededor de OZ (ambos constantes)."""
    P = rot(K, wz * t) * rot(u, giro * t) * P0
    return sp.diff(P, t).subs(t, 0), sp.diff(P, t, 2).subs(t, 0)


# ---------------------------------------------------------------------------------------------------
# Teoría. Ángulos de Euler: OXYZ -(ψ, OZ)-> ONQZ -(θ, ON)-> ONSz -(φ, Oz)-> Oxyz (U §3.14, pp. 129-131)
ps, te, fi = [sp.Function(n)(t) for n in ('psi', 'theta', 'phi')]
dE = V(ps.diff(t), te.diff(t), fi.diff(t))
RE = rot(K, ps) * rot(I, te) * rot(K, fi)                                     # columnas: i', j', k'
M39 = sp.Matrix([[sp.cos(ps), -sp.sin(ps), 0], [sp.sin(ps), sp.cos(ps), 0], [0, 0, 1]])
M310 = sp.Matrix([[0, 1, 0], [0, 0, -sp.sin(te)], [1, 0, sp.cos(te)]])
M311 = sp.Matrix([[0, sp.cos(ps), sp.sin(ps) * sp.sin(te)], [0, sp.sin(ps), -sp.cos(ps) * sp.sin(te)], [1, 0, sp.cos(te)]])
assert _cero(M39 * M310 - M311)                                               # [3.9]·[3.10] = [3.11]
assert _cero(vee((RE.diff(t) * RE.T).applyfunc(sp.simplify)) - M311 * dE)     # [3.12] derivando la orientación
nod = rot(K, ps) * I                                                          # semilínea de nodos positiva
assert _cero(K.cross(RE * K) - sp.sin(te) * nod)                              # (N, Z, z) a derechas
assert _cero(dE[0] * K + dE[1] * nod + dE[2] * (RE * K) - M311 * dE)          # suma de las tres rotaciones
assert _cero(M311.det() + sp.sin(te))                                         # singular solo si sen θ = 0
X, Y, Z = sp.symbols('Omega_X Omega_Y Omega_Z', real=True)
aux = (sp.sin(ps) * X - sp.cos(ps) * Y) / sp.sin(te)
inv = V(Z - sp.cos(te) * aux, sp.cos(ps) * X + sp.sin(ps) * Y, aux)           # relación inversa
assert _cero(M311 * inv - V(X, Y, Z))

# Teoría. Velocidad y aceleración con O fijo: v = Ω × OP; a = Ω̇ × OP + Ω × (Ω × OP), con Ω(t) cualquiera
P0g = V(*sp.symbols('x0 y0 z0', real=True))
Ps, Om_ = RE * P0g, M311 * dE
assert _cero(Ps.diff(t) - Om_.cross(Ps))
# la derivada de Ω × P con dP/dt = Ω × P
assert _cero(Om_.cross(Ps).diff(t) - (Om_.diff(t).cross(Ps) + Om_.cross(Ps.diff(t))))
# con origen en un punto I del eje instantáneo (OI = λ Ω): misma v, pero en a aparece a_I = Ω̇ × OI
lam = sp.symbols('lambda', real=True)
wv, dwv, pv = [V(*sp.symbols(f'{n}1:4', real=True)) for n in ('w', 'dw', 'p')]
oi = lam * wv
assert _cero(wv.cross(pv) - wv.cross(pv - oi))
a_ok = dwv.cross(pv) + wv.cross(wv.cross(pv))
a_IP = dwv.cross(pv - oi) + wv.cross(wv.cross(pv - oi))
assert _cero(a_ok - a_IP - dwv.cross(oi)) and not _cero(a_ok - a_IP)

# ---------------------------------------------------------------------------------------------------
# x1 · disco vertical de radio r sobre carril de radio R. Origen en el punto fijo P (a la altura r)
C1, M1, T1 = V(R, 0, 0), V(R, 0, -r), V(R, 0, r)                              # centro, contacto, punto más alto
wz1 = sp.symbols('w_z', real=True)
wz1 = sp.solve(((-W * I + wz1 * K).cross(M1))[1], wz1)[0]                     # v_M = 0
assert _cero(wz1 - W * r / R)
Om1 = -W * I + wz1 * K
m1 = W * sp.sqrt(1 + r**2 / R**2)
assert _cero(Om1.dot(Om1) - m1**2) and _cero(Om1.cross(M1)) and _cero(Om1 + W / R * M1)
for P_, v_ in ((M1, O), (C1, W * r * J), (T1, 2 * W * r * J)):
    assert _cero(Om1.cross(P_) - v_) and _cero(precesion(wz1, -I, W, P_)[0] - v_)
# el eje instantáneo en todo instante es la recta por P y el contacto
R1 = rot(K, wz1 * t) * rot(-I, W * t)
assert _cero(vee((R1.diff(t) * R1.T).applyfunc(sp.simplify)) - rot(K, wz1 * t) * Om1)
# conos: semiángulos con OZ (hacia abajo) y con PC
ca1, cb1 = M1.dot(I) / M1.norm(), M1.dot(-K) / M1.norm()
assert _cero(ca1 - R / sp.sqrt(R**2 + r**2)) and _cero(cb1 - r / sp.sqrt(R**2 + r**2))
assert _cero(ca1**2 + cb1**2 - 1)                                             # α + β = 90º

# ---------------------------------------------------------------------------------------------------
# x2 · cono de 45º sobre el plano z = 0, contacto según +OY, giro propio ω del vértice a la base
u2 = V(0, 1, 1) / s2
wz2 = sp.symbols('w_z', real=True)
wz2 = sp.solve((W * u2 + wz2 * K)[2], wz2)[0]                                 # Ω contenida en el plano
Om2 = W * u2 + wz2 * K
assert _cero(wz2 + W / s2) and _cero(Om2 - W / s2 * J)
Cc2 = l / s2 * u2                                                             # centro de la base
A2, Ap2, B2 = Cc2 + l / s2 * I, Cc2 - l / s2 * I, l * J
assert _cero(A2 - V(l / s2, l / 2, l / 2)) and _cero(B2 - Cc2 - l / s2 * V(0, 1, -1) / s2)
assert _cero(A2.dot(A2) - l**2)                                               # está en una generatriz
vA2 = Om2.cross(A2)
assert _cero(vA2 - W * l / 2 * V(s2 / 2, 0, -1))
assert _cero(Om2.cross(Ap2) - W * l / 2 * V(s2 / 2, 0, 1))                    # el otro extremo se aleja
mA2 = W * l * sp.sqrt(6) / 4
assert _cero(vA2.dot(vA2) - mA2**2) and _cero(mA2 - l * W / 2 * sp.sqrt(q_(3, 2)))
assert _cero(mA2 - Om2.norm() * sp.sqrt(A2[0]**2 + A2[2]**2))                 # Ω · distancia al eje
for P_ in (A2, Ap2, B2, Cc2, B2 / 3):
    assert _cero(precesion(wz2, u2, W, P_)[0] - Om2.cross(P_))
assert _cero(precesion(wz2, u2, W, B2)[0])                                    # la generatriz de contacto, quieta
assert _cero(precesion(wz2, u2, W, Cc2)[0].norm() - W * l / (2 * s2))
assert _cero(vA2.subs(l, R * s2) - W * R / 2 * V(1, 0, -s2))                  # versión con R: l = R√2
assert _cero(mA2.subs(l, R * s2) - W * R * sp.sqrt(3) / 2)
# otra lectura: ω = proyección de Ω sobre el eje del cono ⇒ Ω = √2 ω y todo sale el doble
Oalt = sp.solve(X * J.dot(u2) - W, X)[0]
assert _cero(Oalt - s2 * W) and _cero(Oalt / Om2.norm() - 2)

# ---------------------------------------------------------------------------------------------------
# x3 · cono R, 4R, eje horizontal según OX, vértice O a altura R. Centro de la base con velocidad v según +OY
G3, M3 = V(4 * R, 0, 0), V(4 * R, 0, -R)
k3 = sp.symbols('k3', real=True)
k3 = sp.solve(((k3 * M3).cross(G3) - v * J)[1], k3)[0]                        # Ω paralela a OM y v_G = v j
Om3 = (k3 * M3).applyfunc(sp.simplify)
assert _cero(Om3 - V(-v / R, 0, v / (4 * R)))
m3 = sp.sqrt(17) * v / (4 * R)
assert _cero(Om3.dot(Om3) - m3**2)
A3 = V(4 * R, R * sp.cos(al), R * sp.sin(al))
vA3 = v * V(-sp.cos(al) / 4, 1 + sp.sin(al), -sp.cos(al))
mA3 = v * sp.sqrt((1 + sp.sin(al))**2 + q_(17, 16) * sp.cos(al)**2)
assert _cero(Om3.cross(A3) - vA3) and _cero(sp.expand(vA3.dot(vA3) - mA3**2))
assert _cero(precesion(v / (4 * R), -I, v / R, A3)[0] - vA3)                  # derivando la posición
assert _cero(precesion(v / (4 * R), -I, v / R, M3)[0]) and _cero(precesion(v / (4 * R), -I, v / R, G3)[0] - v * J)
assert _cero(vA3.subs(al, -sp.pi / 2)) and _cero(vA3.subs(al, sp.pi / 2) - 2 * v * J)
assert _cero(vA3.dot(A3)) and _cero(vA3.dot(Om3))
# es x1 con carril 4R, disco R y ω = v/R
assert _cero(Om1.subs({r: X, R: Y}).subs({X: R, Y: 4 * R}).subs(W, v / R) - Om3)

# ---------------------------------------------------------------------------------------------------
# x4 · triedros: j' = j, k' = (i + k)/√2, terna directa; ω = 5i + 7j + 9k
j4, k4 = J, (I + K) / s2
i4 = j4.cross(k4)
assert _cero(i4 - (I - K) / s2) and _cero(sp.Matrix.hstack(i4, j4, k4).det() - 1)
n4 = K.cross(k4) / K.cross(k4).norm()
assert _cero(n4 - J)
ang4 = {ps: sp.pi / 2, te: sp.pi / 4, fi: 3 * sp.pi / 2}
assert _cero(RE.subs(ang4) - sp.Matrix.hstack(i4, j4, k4))                    # ψ = 90º, θ = 45º, φ = 270º
w4 = V(5, 7, 9)
e4 = M311.subs(ang4).inv() * w4                                               # con la matriz [3.11]
assert _cero(e4 - V(4, 7, 5 * s2))
assert _cero(sp.Matrix.hstack(K, n4, k4).inv() * w4 - e4)                     # descomponiendo según K, N, k'
assert _cero(e4[0] * K + e4[1] * n4 + e4[2] * k4 - w4)
assert _cero(e4[2] * k4 - V(5, 0, 5))
mal4 = w4.dot(k4)                                                             # error típico: proyectar
assert _cero(mal4 - 7 * s2)


# ---------------------------------------------------------------------------------------------------
# p1 · precesión con θ = 30º, ψ̇ = 3 rad/s y φ̇ = ±2 rad/s
def conos(psi_, phi_, th):
    """(|Ω|, β con OZ, α con el eje Oz) a partir de la suma de rotaciones; comprueba la rodadura."""
    u = V(sp.sin(th), 0, sp.cos(th))
    om = psi_ * K + phi_ * u
    m = sp.sqrt(sp.expand(om.dot(om)))
    be, a_ = sp.acos(om.dot(K) / m), sp.acos(om.dot(u) / m)
    I_ = om / m                                                               # punto del eje en la esfera de radio 1
    assert sp.N(precesion(psi_, u, phi_, I_)[0].norm(), 30) < 1e-20           # velocidad nula, derivando
    assert abs(sp.N(psi_ * sp.sin(be) - abs(phi_) * sp.sin(a_), 30)) < 1e-20  # polodia y herpolodia: igual arco
    return m, be, a_


mp, bp, ap = conos(3, 2, sp.pi / 6)
mr, br, ar = conos(3, -2, sp.pi / 6)
assert _cero(mp**2 - 13 - 6 * sp.sqrt(3)) and _cero(mr**2 - 13 + 6 * sp.sqrt(3))
assert abs(sp.N(bp + ap - sp.pi / 6, 30)) < 1e-20                             # exteriores: α + β = θ
assert abs(sp.N(ar - br - sp.pi / 6, 30)) < 1e-20                             # fijo interior al móvil: α − β = θ

# ---------------------------------------------------------------------------------------------------
# p2 · aceleraciones en el cono de x2 con ω constante
dOm2 = (wz2 * K).cross(Om2)
assert _cero(dOm2 - W**2 / 2 * I)
assert _cero((rot(K, wz2 * t) * Om2).diff(t).subs(t, 0) - dOm2)
ac2 = lambda P_: dOm2.cross(P_) + Om2.cross(Om2.cross(P_))
aA2, aB2 = ac2(A2), ac2(B2)
assert _cero(aA2 - W**2 * l / 4 * V(-s2, -1, 0)) and _cero(aB2 - W**2 * l / 2 * K)
assert _cero(precesion(wz2, u2, W, A2)[1] - aA2) and _cero(precesion(wz2, u2, W, B2)[1] - aB2)
assert _cero(aA2.norm() - sp.sqrt(3) / 4 * W**2 * l)

# x4 del tema 2 (esfera, Septiembre 2015 reserva P-2): θ = 60º, ψ̇ = 3, φ̇ = 5
m15, b15, a15 = conos(3, 5, sp.pi / 3)
assert _cero(m15 - 7) and abs(sp.N(b15 + a15 - sp.pi / 3, 30)) < 1e-20

# interactivo precesion-conos.js: misma lógica que la escena (conos con nappes que contienen la semirrecta del eje instantáneo)
import math


def clasifica(pd, fd, th_deg):
    """(β, α, θ', tipo) con las mismas definiciones que assets/escenas/precesion-conos.js"""
    th_ = math.radians(th_deg)
    K = (0.0, 0.0, 1.0)
    u = (0.0, -math.sin(th_), math.cos(th_))                                      # ψ = 0: u = (0, −sen θ, cos θ)
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    Om = tuple(pd * K[i] + fd * u[i] for i in range(3))
    m = math.sqrt(dot(Om, Om))
    d = tuple(x / m for x in Om)
    e1 = 1 if dot(d, K) >= 0 else -1
    d1 = tuple(e1 * x for x in d)
    be = math.acos(min(1, abs(dot(d, K))))
    s = 1 if dot(u, d1) >= 0 else -1
    al = math.acos(min(1, abs(dot(d, u))))
    aK, aU = K, tuple(s * x for x in u)
    tp = math.acos(max(-1, min(1, dot(aK, aU))))
    # U p. 133: el tipo se define por la posición de los conos (fijo exterior = progresiva, fijo interior = retrógrada), no por los signos
    if abs(be + al - tp) < 1e-9:
        tipo = 'progresiva'                                                       # conos exteriores
    elif abs(al - be - tp) < 1e-9:
        tipo = 'retrograda fijo dentro del movil'
    elif abs(be - al - tp) < 1e-9:
        tipo = 'movil dentro del fijo'
    else:
        tipo = '?'
    if pd * fd > 0:
        assert tipo == 'progresiva'                                               # mismo signo: Ω entre los ejes, conos exteriores
    return be, al, tp, tipo.strip(), m


for pd_, fd_, th_, tipo_ in ((3, 2, 30, 'progresiva'), (-3, -2, 30, 'progresiva'), (3, -2, 30, 'retrograda fijo dentro del movil'),
                             (2, -3, 30, 'movil dentro del fijo'), (-2, 3, 30, 'movil dentro del fijo'),
                             (3, 2, 90, 'progresiva'), (3, -2, 90, 'progresiva'),     # θ = 90º (X1): conos siempre exteriores, con cualquier signo
                             (1, 4, 60, 'progresiva'), (2, -1, 75, 'progresiva'),     # |φ̇| > |ψ̇| cos θ: exteriores por la hoja opuesta
                             (3, -3, 30, 'progresiva'), (1, -4, 75, 'movil dentro del fijo')):
    be_, al_, tp_, tipo, m_ = clasifica(pd_, fd_, th_)
    assert tipo == tipo_, (pd_, fd_, th_, tipo)
    assert abs(abs(fd_) * math.sin(al_) - abs(pd_) * math.sin(be_)) < 1e-9              # rodadura sin deslizar
import random                                                                      # regla por casos de §6 (θ < 90º, ψ̇ > 0) contra la geometría
random.seed(5)
for _ in range(400):
    th_, pd_, fd_ = random.uniform(5, 85), random.uniform(0.5, 4), random.uniform(-4, 4)
    c_ = math.cos(math.radians(th_))
    if abs(fd_) < 0.05 or min(abs(abs(fd_) - pd_ * c_), abs(abs(fd_) - pd_ / c_), abs(fd_ * c_ - pd_)) < 0.05:
        continue
    be_, al_, tp_, tipo, m_ = clasifica(pd_, fd_, th_)
    if fd_ > 0 or abs(fd_) > pd_ * c_ and abs(fd_) < pd_ / c_:
        esperado = 'progresiva'
        if fd_ > 0:
            assert abs(be_ + al_ - math.radians(th_)) < 1e-9
        else:
            assert abs(be_ + al_ - (math.pi - math.radians(th_))) < 1e-9
    elif abs(fd_) < pd_ * c_:
        esperado = 'retrograda fijo dentro del movil'
        assert abs(al_ - be_ - math.radians(th_)) < 1e-9
    else:
        esperado = 'movil dentro del fijo'
        assert abs(be_ - al_ - math.radians(th_)) < 1e-9
    assert tipo == esperado, (th_, pd_, fd_, tipo)
be_, al_, tp_, tipo, m_ = clasifica(2, -3, 30)                                       # «otro caso» de P1
assert abs(math.degrees(be_) - 68.26) < 5e-3 and abs(math.degrees(al_) - 38.26) < 5e-3 and abs(be_ - al_ - tp_) < 1e-9
be_, al_, tp_, tipo, m_ = clasifica(2, -4, 60)                                       # cono fijo plano: ψ̇ + φ̇ cos θ = 0
assert abs(math.degrees(be_) - 90) < 1e-6 and abs(math.degrees(al_) - 30) < 1e-6 and abs(be_ + al_ - (math.pi - math.pi / 3)) < 1e-9
be_, al_, tp_, tipo, m_ = clasifica(3, 2, 30)
assert abs(m_ - 4.837) < 1e-3 and abs(math.degrees(be_) - 11.93) < 5e-3 and abs(math.degrees(al_) - 18.07) < 5e-3   # valor por defecto


def comprobaciones(c):
    """c(ejercicio, descripcion, valor, decimales) registra una comprobación."""
    g_ = 180 / sp.pi
    n1 = {R: 4, r: 3, W: 2}
    # El disco de x1 ya está publicado como x3 del tema 2 con los mismos números: las dos páginas deben coincidir.
    raiz = pathlib.Path(__file__).resolve().parents[2] / 'contenido'
    t2 = str(raiz / 'tema_02' / 'ejercicios' / 'x3')                              # ruta absoluta: la prueba la respeta
    c(t2, 'Ω = 2,5 rad/s', Om1.subs(n1).norm(), 1)
    c(t2, 'α = 36,87º', sp.acos(ca1.subs(n1)) * g_, 2)
    c(t2, 'β = 53,13º', sp.acos(cb1.subs(n1)) * g_, 2)
    if not (raiz / 'tema_05' / 'tema.json').exists():
        return                                                                # tema aún sin escribir: nada que buscar
    # x1: ejemplo R = 4 m, r = 3 m, ω = 2 rad/s
    c('x1', 'ω_z = 1,5 rad/s', wz1.subs(n1), 1)
    c('x1', 'Ω = 2,5 rad/s', Om1.subs(n1).norm(), 1)
    c('x1', 'α = 36,87º', sp.acos(ca1.subs(n1)) * g_, 2)
    c('x1', 'β = 53,13º', sp.acos(cb1.subs(n1)) * g_, 2)
    c('x1', 'v_T = 12 m/s', Om1.cross(T1).subs(n1).norm(), 0)
    # x2: ejemplo l = 2 m, ω = 3 rad/s
    n2 = {l: 2, W: 3}
    c('x2', 'Ω = 2,121 rad/s', Om2.subs(n2).norm(), 3)
    c('x2', 'v_z = -3 m/s', -vA2.subs(n2)[2], 0)
    c('x2', '|v_A| = 3,674 m/s', mA2.subs(n2), 3)
    c('x2', 'coeficiente 0,612', sp.sqrt(6) / 4, 3)
    c('x2', 'versión con R: coeficiente 0,866', sp.sqrt(3) / 2, 3)
    # x3: ejemplo R = 0,5 m, v = 2 m/s, α = 30º
    n3 = {R: q_(1, 2), v: 2, al: sp.pi / 6}
    c('x3', '|Ω| = 4,123 rad/s', m3.subs(n3), 3)
    c('x3', 'v_x = -0,433 m/s', -vA3.subs(n3)[0], 3)
    c('x3', 'v_z = -1,732 m/s', -vA3.subs(n3)[2], 3)
    c('x3', '|v_A| = 3,491 m/s', mA3.subs(n3), 3)
    c('x3', 'coeficiente 1,031', sp.sqrt(17) / 4, 3)
    c('x3', 'cono móvil 14,04º', sp.atan(q_(1, 4)) * g_, 2)
    c('x3', 'cono fijo 75,96º', sp.atan(4) * g_, 2)
    # x4
    c('x4', 'φ̇ = 7,071 rad/s', e4[2], 3)
    c('x4', 'proyección errónea 9,899', mal4, 3)
    # p1
    for m_, b_, a_, s in ((mp, bp, ap, '+2'), (mr, br, ar, '-2')):
        c('p1', f'Ω con φ̇ = {s}', m_, 3)
        c('p1', f'β con φ̇ = {s}', b_ * g_, 2)
        c('p1', f'α con φ̇ = {s}', a_ * g_, 2)
    # p2: l = 2 m, ω = 3 rad/s
    c('p2', "a de la generatriz de contacto, en la base: 9 m/s²", aB2.subs(n2).norm(), 0)
    c('p2', 'dΩ/dt = 4,5 rad/s²', dOm2.subs(n2).norm(), 1)
    c('p2', 'a_x = -6,364 m/s²', -aA2.subs(n2)[0], 3)
    c('p2', '|a_A| = 7,794 m/s²', aA2.subs(n2).norm(), 3)
