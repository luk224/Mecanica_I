"""Tema 6 (estática del punto): resultados recalculados con sympy a partir de los datos del enunciado,
y dónde deben aparecer en la página.

x1 = Examen Septiembre 2012 (ordinaria) P-3 (= U Ejercicio 4.1, p. 187; sol. pp. 189-190)
x2 = Examen Septiembre 2010 (ordinaria) P-2, Junio 2011 (2ª semana) P-3, Junio 2017 (2ª semana) P-3,
     Septiembre 2018 (reserva) P-2 y Septiembre 2019 (reserva) P-2 (= U Ejercicio 4.3, p. 187; sol. pp. 193-194)
x3 = Examen Junio 2015 (2ª semana) P-2 (= U Ejercicio 4.4, pp. 187-188; sol. pp. 194-196)
x4 = Examen Junio 2013 (1ª semana) P-3
e2 = U Ejercicio 4.2, p. 187 (sol. pp. 190-192)
p1 = ejemplo propio: superficie lisa con [4.1] y estabilidad según el tipo de punto
p2 = ejemplo propio: línea lisa como intersección de dos superficies [4.3] y en paramétricas [4.2]
p3 = ejemplo propio: superficie con rozamiento
p4 = ejemplo propio: línea con rozamiento
Los equilibrios se obtienen resolviendo las ecuaciones y se contrastan con los puntos estacionarios del potencial.
Los resultados simbólicos se comprueban con assert al cargar el módulo.
"""
import sympy as sp

V = lambda *a: sp.Matrix(a)
x, y, z, u = sp.symbols('x y z u', real=True)
q_ = sp.Rational


def _cero(e):
    if isinstance(e, sp.MatrixBase):
        return all(_cero(k) for k in e)
    return sp.simplify(e) == 0


def grad(f, vs=(x, y, z)):
    return V(*[sp.diff(f, s) for s in vs])


# ---------------------------------------------------------------------------------------------------
# x1 · punto libre con tres repulsiones y peso. Repulsiva = se aleja del plano: a x|x|, no a x² con cualquier signo
a, b, c_, p = sp.symbols('a b c p', positive=True)
X, Y, Z = sp.symbols('X Y Z', positive=True)                                   # |x|, |y|, |z|
F1 = V(a * x * sp.Abs(x), b * y * sp.Abs(y), c_ * z * sp.Abs(z) - p)
z1 = sp.sqrt(p / c_)
eq1 = {x: 0, y: 0, z: z1}
assert _cero(F1.subs(eq1))
assert sp.solve(c_ * Z**2 - p, Z) == [z1]                                      # z > 0: única raíz
assert (-c_ * Z**2 - p).is_negative                                            # z < 0: repulsión y peso hacia abajo, no hay equilibrio
U1 = -a * sp.Abs(x)**3 / 3 - b * sp.Abs(y)**3 / 3 - c_ * sp.Abs(z)**3 / 3 + p * z
for sx in (1, -1):                                                             # F = -grad U en cada semiespacio
    for s_, i in ((x, 0), (y, 1), (z, 2)):
        A = sp.symbols('A', positive=True)
        assert _cero((-sp.diff(U1.subs(s_, sx * A), A) * sx - F1[i].subs(s_, sx * A)))
Uzz = sp.diff(-c_ * Z**3 / 3 + p * Z, Z, 2).subs(Z, z1)
assert _cero(Uzz + 2 * sp.sqrt(p * c_))                                        # máximo según z
# máximo estricto: U - U0 = -a|x|³/3 - b|y|³/3 - c/3 (z - z0)² (z + 2 z0) < 0
assert _cero(sp.expand(-c_ * Z**3 / 3 + p * Z - (-c_ * z1**3 / 3 + p * z1) + c_ / 3 * (Z - z1)**2 * (Z + 2 * z1)))
# lectura literal F = a x² i, ...: dos raíces z = ±; en ninguna hay mínimo de U (inflexión en x e y)
Ul = -a * x**3 / 3 - b * y**3 / 3 - c_ * z**3 / 3 + p * z
for s in (1, -1):
    assert _cero(grad(Ul).subs({x: 0, y: 0, z: s * z1})) and _cero(sp.diff(Ul, z, 2).subs(z, s * z1) + 2 * s * c_ * z1)
    assert _cero(sp.diff(Ul, x, 2).subs(x, 0)) and sp.diff(Ul, x, 3) == -2 * a

# ---------------------------------------------------------------------------------------------------
# x2 · hipérbola xy = k, OY vertical
P, lam, mu, k = sp.symbols('P lambda mu k', positive=True)
Fx, Fy, L = sp.symbols('F_x F_y L', real=True)
h = V(x * y - k)[0]
N2 = L * grad(h)[:2, 0]
s2 = sp.solve([(Fx + N2[0]).subs({x: a, y: b}), (-P + N2[1]).subs({x: a, y: b})], [Fx, L], dict=True)[0]
assert _cero(s2[Fx] + P * b / a) and _cero(s2[L] - P / a)
assert _cero(N2.subs({x: a, y: b, L: P / a}).norm() - P / a * sp.sqrt(a**2 + b**2))
assert _cero(sp.solve(V(Fx, -P).dot(V(1, -b / a)), Fx)[0] + P * b / a)         # con [4.2]: x = u, y = k/u, tangente (1, -b/a)
gen = V(-L * b, P - L * a)                                                     # familia general del E4.3
assert _cero(gen + V(0, -P) + N2.subs({x: a, y: b}))
U2 = P * b / a * x + P * a * b / x                                             # F constante: el equilibrio es un mínimo
assert _cero(sp.diff(U2, x).subs(x, a)) and sp.simplify(sp.diff(U2, x, 2).subs(x, a)).is_positive
# con rozamiento: valores límite de F, P tg(θ ∓ φ) con tg θ = b/a (μ = tg φ)
th, ph, F_ = sp.symbols('theta varphi F', positive=True)
Ft, Fn = P * sp.sin(th) - F_ * sp.cos(th), P * sp.cos(th) + F_ * sp.sin(th)
for s in (1, -1):
    assert _cero(sp.simplify(sp.expand_trig((Ft - s * sp.tan(ph) * Fn).subs(F_, P * sp.tan(th - s * ph)))))

# ---------------------------------------------------------------------------------------------------
# x3 · superficie de revolución r z = a, fuerza (b/r) hacia OZ. Componentes (radial, axial)
r = sp.symbols('r', positive=True)
f3 = r * z - a
s3 = sp.solve([-b / r + L * z, -P + L * r, f3], [r, z, L], dict=True)
assert len(s3) == 1 and _cero(V(s3[0][r] - P * a / b, s3[0][z] - b / P, s3[0][L] - b / a))
r3, z3, l3 = P * a / b, b / P, b / a
N3 = l3 * V(z3, r3)
assert _cero(N3 - V(b**2 / (P * a), P))                                        # hacia fuera y hacia arriba
U3 = b * sp.log(r) + P * a / r
assert _cero(sp.diff(U3, r).subs(r, r3)) and _cero(sp.diff(U3, r, 2).subs(r, r3) - b / r3**2)   # mínimo en el meridiano
g3 = a / r
K3 = sp.simplify(sp.diff(g3, r) * sp.diff(g3, r, 2) / (r * (1 + sp.diff(g3, r)**2)**2))
assert K3.is_negative                                                          # todos los puntos son hiperbólicos

# ---------------------------------------------------------------------------------------------------
# x4 · elipsoide de revolución: a sobre OZ (semieje de revolución), b radio ecuatorial
m, g, rho = sp.symbols('m g rho', real=True, positive=True)
R_ = sp.symbols('R', real=True)
f4 = R_**2 / b**2 + z**2 / a**2 - 1
ec4 = [-k * m * R_ + L * sp.diff(f4, R_), -m * g + L * sp.diff(f4, z), f4]
z4, l4 = g * a**2 / (k * b**2), k * m * b**2 / 2
r4c = b**2 * (1 - g**2 * a**2 / (k**2 * b**4))                                 # r² en el paralelo
polos = [{R_: 0, z: s * a, L: s * m * g * a / 2} for s in (1, -1)]
for s in polos:
    assert all(_cero(e.subs(s)) for e in ec4)
    assert _cero((L * sp.diff(f4, z)).subs(s) - m * g)                         # N = mg hacia arriba en los dos polos
assert _cero(ec4[0].subs(L, l4)) and _cero(ec4[1].subs({L: l4, z: z4})) and _cero(f4.subs({z: z4}).subs(R_, sp.sqrt(r4c)))
U4 = k * m * b**2 / 2 * (1 - z**2 / a**2) + m * g * z                          # potencial sobre la superficie
assert _cero(sp.diff(U4, z).subs(z, z4)) and sp.diff(U4, z, 2).is_negative     # paralelo: máximo
assert _cero(sp.diff(U4, z).subs(z, a) - m * (g - k * b**2 / a))               # polo superior: mínimo si k b² > g a
assert sp.diff(U4, z).subs(z, -a).is_positive                                  # polo inferior: mínimo siempre
# la otra lectura (a radio ecuatorial, b sobre OZ) es la misma con a <-> b
sw = {a: b, b: a}
f4b = R_**2 / a**2 + z**2 / b**2 - 1
assert _cero((-m * g + L * sp.diff(f4b, z)).subs({L: k * m * a**2 / 2, z: z4.subs(sw, simultaneous=True)}))

# ---------------------------------------------------------------------------------------------------
# e2 · hélice lisa con repulsión desde el origen
rr = sp.symbols('r', positive=True)
hel = V(rr * sp.cos(u), rr * sp.sin(u), k * u)
Fe = c_ * hel - V(0, 0, p)
fu = sp.simplify(Fe.dot(hel.diff(u)))
assert _cero(fu - k * (c_ * k * u - p)) and sp.solve(fu, u) == [p / (c_ * k)]
u0 = p / (c_ * k)
Re = -Fe.subs(u, u0)
assert _cero(Re + c_ * rr * V(sp.cos(u0), sp.sin(u0), 0))
Ue = -c_ * k**2 * u**2 / 2 + k * p * u
assert _cero(sp.diff(Ue, u) + fu) and _cero(sp.diff(Ue, u, 2) + c_ * k**2)
assert _cero((-c_ * hel.dot(hel) / 2 + p * hel[2]) - Ue + c_ * rr**2 / 2)       # = potencial espacial, salvo constante

# ---------------------------------------------------------------------------------------------------
# p1 · paraboloide x² + y² = 4z con F = (6, 0, -8) N, y los tipos de punto en el origen con P = 10 N
fp1 = x**2 + y**2 - 4 * z
Fp1 = V(6, 0, -8)
sp1 = sp.solve(list(Fp1 + L * grad(fp1)) + [fp1], [x, y, z, L], dict=True)
assert sp1 == [{x: q_(3, 2), y: 0, z: q_(9, 16), L: -2}]
Rp1 = (L * grad(fp1)).subs(sp1[0])
assert Rp1 == -Fp1
Up1 = -Fp1.dot(V(x, y, (x**2 + y**2) / 4))
assert sp.hessian(Up1, (x, y)).is_positive_definite and _cero(grad(Up1, (x, y)).subs(sp1[0]))   # estable
tipos = {}
for nom, sup in (('cuenco', x**2 + y**2), ('cúpula', -x**2 - y**2), ('canal', x**2), ('silla', x**2 - y**2)):
    assert grad(z - sup).subs({x: 0, y: 0, z: 0}) == V(0, 0, 1)                # R = λ k con λ = P
    d = q_(1, 10)
    tipos[nom] = (10 * sup.subs({x: d, y: 0}), 10 * sup.subs({x: 0, y: d}))
assert tipos == {'cuenco': (q_(1, 10),) * 2, 'cúpula': (-q_(1, 10),) * 2, 'canal': (q_(1, 10), 0), 'silla': (q_(1, 10), -q_(1, 10))}

# ---------------------------------------------------------------------------------------------------
# p2 · cilindro x² + y² = 25 y plano z = x, F = (2, -6, -10) N
M_ = sp.symbols('M', real=True)
fp2, gp2, Fp2 = x**2 + y**2 - 25, z - x, V(2, -6, -10)
sp2 = sp.solve(list(Fp2 + L * grad(fp2) + M_ * grad(gp2)) + [fp2, gp2], [x, y, z, L, M_], dict=True)
assert sorted((s[x], s[y], s[z], s[L], s[M_]) for s in sp2) == [(-4, -3, -4, -1, 10), (4, 3, 4, 1, 10)]
cur = V(5 * sp.cos(u), 5 * sp.sin(u), 5 * sp.cos(u))
fu2 = sp.expand(Fp2.dot(cur.diff(u)))
assert _cero(fu2 - (40 * sp.sin(u) - 30 * sp.cos(u)))
Up2 = -Fp2.dot(cur)
assert _cero(sp.diff(Up2, u) + fu2)
uA = sp.atan(q_(3, 4))
assert [sp.simplify(Up2.subs(u, w)) for w in (uA, uA + sp.pi)] == [50, -50]
assert [sp.simplify(sp.diff(Up2, u, 2).subs(u, w)) for w in (uA, uA + sp.pi)] == [-50, 50]     # A inestable, B estable

# ---------------------------------------------------------------------------------------------------
# p3 · superficies con rozamiento
Fp3 = V(3, 4, -10)
mu3 = sp.sqrt(Fp3[0]**2 + Fp3[1]**2) / sp.Abs(Fp3[2])
assert mu3 == q_(1, 2)
phi3 = sp.atan(q_(3, 4))                                                       # cúpula de radio 2 m, μ = 0,75
assert (2 * sp.cos(phi3), 2 * sp.sin(phi3)) == (q_(8, 5), q_(6, 5))

# ---------------------------------------------------------------------------------------------------
# p4 · hélice rugosa r = 4 m, k = 3 m, P = 10 N
T4 = V(-4 * sp.sin(u), 4 * sp.cos(u), 3)
P4 = V(0, 0, -10)
t4 = T4 / 5
assert _cero(T4.norm()**2 - 25)
Ft4 = sp.Abs(sp.simplify(P4.dot(t4)))
Fn4 = sp.simplify(P4 - P4.dot(t4) * t4).applyfunc(sp.simplify)
Fn4m = sp.sqrt(sp.simplify(Fn4.dot(Fn4)))
assert (Ft4, Fn4m) == (6, 8)
al4 = sp.atan(Ft4 / Fn4m)                                                      # ángulo con el plano normal
be4 = sp.acos(Ft4 / 10)                                                        # ángulo con la tangente
assert abs(sp.N(al4 + be4 - sp.pi / 2)) < 1e-12
ur = V(sp.cos(u), sp.sin(u), 0)
assert _cero(ur.dot(T4)) and _cero(ur.dot(Fn4))                                # una fuerza radial H es normal y perpendicular a F_n
H4 = sp.sqrt((Ft4 / q_(1, 2))**2 - Fn4m**2)                                    # μ = 0,5: F_t = μ sqrt(F_n² + H²)
assert _cero(H4 - 4 * sp.sqrt(5))
# μ = 0,5: desliza, aunque α ≤ 90º - φ; el criterio correcto es α ≤ φ, o bien β ≥ 90º - φ
assert Ft4 > Fn4m / 2 and al4 < sp.pi / 2 - sp.atan(q_(1, 2)) and al4 > sp.atan(q_(1, 2)) and be4 < sp.pi / 2 - sp.atan(q_(1, 2))


# ---------------------------------------------------------------------------------------------------
# interactivo cono-rozamiento-punto: μ = 0,6, F = 10 N, α = 25º (F con la normal) sobre un plano horizontal
mu_i, F_i, al_i = q_(3, 5), 10, 25 * sp.pi / 180
Fn_i, Ft_i = F_i * sp.cos(al_i), F_i * sp.sin(al_i)
assert abs(float(Fn_i) - 9.063) < 1e-3 and abs(float(Ft_i) - 4.226) < 1e-3
assert abs(float(mu_i * Fn_i) - 5.438) < 1e-3 and abs(float(sp.atan(mu_i) * 180 / sp.pi) - 30.96) < 1e-2
# F_t <= mu F_n  <=>  tg α <= mu  <=>  α <= φ (no depende de F)
assert (Ft_i <= mu_i * Fn_i) == (sp.tan(al_i) <= mu_i) == (al_i <= sp.atan(mu_i))


def comprobaciones(c):
    """c(ejercicio, descripcion, valor, decimales) registra una comprobación."""
    g_ = 180 / sp.pi
    # x1: p = 12 N, c = 3 N/m²
    n1 = {p: 12, c_: 3}
    c('x1', 'z0 = 2 m', z1.subs(n1), 0)
    c('x1', 'U_zz = -12 N/m', -Uzz.subs(n1), 0)
    # x2: P = 10 N, (a, b) = (2; 1,5) m
    n2 = {P: 10, a: 2, b: q_(3, 2)}
    c('x2', 'F = 7,5 N', (P * b / a).subs(n2), 1)
    c('x2', 'N = 12,5 N', (P / a * sp.sqrt(a**2 + b**2)).subs(n2), 1)
    # x3: P = 10 N, a = 3 m², b = 15 N·m
    n3 = {P: 10, a: 3, b: 15}
    c('x3', 'r = 2 m', r3.subs(n3), 0)
    c('x3', 'z = 1,5 m', z3.subs(n3), 1)
    c('x3', 'F = 7,5 N', (b / r3).subs(n3), 1)
    c('x3', 'N = 12,5 N', N3.subs(n3).norm(), 1)
    # x4: m = 2 kg, a = 1 m, b = 1,4 m, k = 10 s⁻², g = 9,8 m/s²
    n4 = {m: 2, a: 1, b: q_(7, 5), k: 10, g: q_(49, 5)}
    r4 = sp.sqrt(r4c)
    c('x4', 'k mínima = 5 s⁻²', (g * a / b**2).subs(n4), 0)
    c('x4', 'z = 0,5 m', z4.subs(n4), 1)
    c('x4', 'r = 1,212 m', r4.subs(n4), 3)
    c('x4', 'F = 24,25 N', (k * m * r4).subs(n4), 2)
    c('x4', 'N = 31,18 N', sp.sqrt((k * m * r4)**2 + (m * g)**2).subs(n4), 2)
    c('x4', 'U polo superior = 19,6 J', U4.subs(z, a).subs(n4), 1)
    c('x4', 'U paralelo = 24,5 J', U4.subs(z, z4).subs(n4), 1)
    c('x4', 'U polo inferior = -19,6 J', -U4.subs(z, -a).subs(n4), 1)
    # e2: p = 12 N, c = 3 N/m, r = 2 m, k = 2 m
    ne = {p: 12, c_: 3, rr: 2, k: 2}
    c('e2', 'u0 = 2 rad', u0.subs(ne), 0)
    c('e2', 'x0 = -0,832 m', -hel[0].subs(u, u0).subs(ne), 3)
    c('e2', 'y0 = 1,819 m', hel[1].subs(u, u0).subs(ne), 3)
    c('e2', 'z0 = 4 m', hel[2].subs(u, u0).subs(ne), 0)
    c('e2', 'R = 6 N', sp.simplify(Re.subs(ne)).norm(), 0)
    # p1
    c('p1', 'x = 1,5 m', sp1[0][x], 1)
    c('p1', 'z = 0,5625 m', sp1[0][z], 4)
    c('p1', 'R = 10 N', Rp1.norm(), 0)
    c('p1', 'ΔU = 0,1 J', tipos['cuenco'][0], 1)
    # p2
    c('p2', 'u_A = 36,87º', uA * g_, 2)
    c('p2', 'u_B = 216,87º', uA * g_ + 180, 2)
    c('p2', 'R = 11,83 N', Fp2.norm(), 2)
    c('p2', 'U_A = 50 J', Up2.subs(u, uA), 0)
    # p3
    c('p3', 'α = 26,57º', sp.atan(mu3) * g_, 2)
    c('p3', 'φ = 36,87º', phi3 * g_, 2)
    c('p3', 'altura 1,6 m', 2 * sp.cos(phi3), 1)
    c('p3', 'radio 1,2 m', 2 * sp.sin(phi3), 1)
    c('p3', 'N a 30º = 8,66 N', 10 * sp.cos(sp.pi / 6), 2)
    c('p3', 'μN a 30º = 6,50 N', q_(3, 4) * 10 * sp.cos(sp.pi / 6), 2)
    # p4
    c('p4', 'α = 36,87º', al4 * g_, 2)
    c('p4', 'β = 53,13º', be4 * g_, 2)
    c('p4', 'μ mínimo = 0,75', Ft4 / Fn4m, 2)
    c('p4', 'φ = 38,66º', sp.atan(q_(4, 5)) * g_, 2)
    c('p4', '90º - φ = 51,34º', 90 - sp.atan(q_(4, 5)) * g_, 2)
    c('p4', 'H = 8,94 N', H4, 2)
    # leyes del rozamiento (ejemplo mínimo de la teoría): bloque de 100 N con μ = 0,4
    c('pagina', 'μN = 40 N (bloque de 100 N, μ = 0,4)', q_(2, 5) * 100, 0)
    c('pagina', '30 N < 40 N: no desliza; 50 N > 40 N: desliza', 50 - q_(2, 5) * 100, 0)
