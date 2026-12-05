"""Tema 1 (cinemática del punto): resultados recalculados con sympy a partir de los datos del enunciado,
y dónde deben aparecer en la página.

Ejercicios: e1, e2, e3 = U Ejercicios 1.1, 1.2, 1.3 (p. 55; sol. pp. 57-63) -> resultados simbólicos,
comprobados con assert al cargar el módulo. p1-p5 = ejemplos propios (p4, p5: Práctica) -> números que se buscan en
contenido/tema_01/ejercicios/pN.html (signos: se registran módulos para no depender de «-» o «−»).
"""
import sympy as sp

t = sp.symbols('t', nonnegative=True)


def _cero(e):
    return sp.simplify(e) == 0


# ---------------------------------------------------------------------------------------------------
# e1 · U Ejercicio 1.1: parábola y^2 = 2 p x, aceleración paralela a y = a x, sale del vértice con |v| = v0
p, a, v0 = sp.symbols('p a v_0', positive=True)
y = (p - sp.sqrt(p**2 - 2 * a * p * v0 * t)) / a          # ecuación horaria (signo «−»)
x = y**2 / (2 * p)
xd, yd = sp.diff(x, t), sp.diff(y, t)
xdd, ydd = sp.diff(x, t, 2), sp.diff(y, t, 2)
assert _cero(y.subs(t, 0)) and _cero(x.subs(t, 0))         # parte del vértice
assert _cero(xd.subs(t, 0)) and _cero(yd.subs(t, 0) - v0)  # v(0) = v0 j (tangente vertical en el vértice)
assert _cero(ydd - a * xdd)                                # a paralela a y = a x
u = sp.symbols('u', positive=True)                         # u = p - a y > 0 (rama que parte del vértice)
Y = (p - u) / a
_sub = {t: (p**2 - u**2) / (2 * a * p * v0)}               # t en función de y (de p y - a y²/2 = p v0 t)
assert _cero(y.subs(_sub) - Y)
assert _cero(xd.subs(_sub) - v0 * Y / (p - a * Y))          # ẋ(y)
assert _cero(yd.subs(_sub) - p * v0 / (p - a * Y))          # ẏ(y)
assert _cero(xdd.subs(_sub) - p**2 * v0**2 / (p - a * Y)**3)  # ẍ(y)
assert _cero(ydd.subs(_sub) - a * p**2 * v0**2 / (p - a * Y)**3)  # ÿ(y)
# la raíz con «+» no pasa por el vértice en t = 0
assert not _cero(((p + sp.sqrt(p**2 - 2 * a * p * v0 * t)) / a).subs(t, 0))

# ---------------------------------------------------------------------------------------------------
# e2 · U Ejercicio 1.2: hipérbola x y = k, extremo de v (aplicado en P) sobre OX
k, X = sp.symbols('k X', positive=True)
yh = k / X
vx, vy = X, -yh                                            # v = P P0 con P0 = (2x, 0)
x0 = sp.solve(sp.Eq(0 - yh, sp.diff(yh, X) * (sp.Symbol('x_0') - X)), sp.Symbol('x_0'))[0]
assert _cero(x0 - 2 * X)                                   # la tangente corta a OX en x0 = 2x
assert _cero(vx * sp.diff(yh, X) - vy)                     # v es tangente a la hipérbola
yy = sp.symbols('y', positive=True)
assert _cero(sp.sqrt(vx**2 + vy**2).subs(X, k / yy) - sp.sqrt(k**2 + yy**4) / yy)  # |v| = sqrt(k^2+y^4)/y
assert _cero(vx * vy + k)                                  # hodógrafa  X Y = -k

# ---------------------------------------------------------------------------------------------------
# e3 · U Ejercicio 1.3: a_t = a, a_n = b constantes, v(0) = v0 (parte del origen con v0 según +OX)
A, B = sp.symbols('a b', positive=True)
ph = sp.symbols('varphi', real=True)
m = 2 * A / B
vph = v0 * sp.exp(A * ph / B)                              # hodógrafa (polar): v = v0 e^{a φ / b}
# trayectoria en función de φ (ángulo de la tangente con OX); ds = ρ dφ = v^2/b dφ
xs = v0**2 / B * (sp.exp(m * ph) * (m * sp.cos(ph) + sp.sin(ph)) - m) / (1 + m**2)
ys = v0**2 / B * (sp.exp(m * ph) * (m * sp.sin(ph) - sp.cos(ph)) + 1) / (1 + m**2)
assert _cero(sp.diff(xs, ph) - vph**2 / B * sp.cos(ph))
assert _cero(sp.diff(ys, ph) - vph**2 / B * sp.sin(ph))
assert _cero(xs.subs(ph, 0)) and _cero(ys.subs(ph, 0))
# espiral logarítmica de polo (xc, yc), «radio» C e^{2aφ/b}, desfase α con tg α = b/(2a)
xc, yc = -2 * A * v0**2 / (B**2 + 4 * A**2), B * v0**2 / (B**2 + 4 * A**2)
C = v0**2 / sp.sqrt(B**2 + 4 * A**2)
al = sp.atan(B / (2 * A))
assert _cero(sp.expand_trig(xs - xc - C * sp.exp(m * ph) * sp.cos(ph - al)))
assert _cero(sp.expand_trig(ys - yc - C * sp.exp(m * ph) * sp.sin(ph - al)))
# arco desde el punto inicial: s = v0^2/(2a) (e^{2aφ/b} - 1)  (equivale a v^2 = v0^2 + 2 a s)
s_ph = v0**2 / (2 * A) * (sp.exp(m * ph) - 1)
assert _cero(vph**2 - v0**2 - 2 * A * s_ph)
# ley horaria: φ(t) = (b/a) ln(1 + a t / v0); comprobación completa con la trayectoria en t
pht = B / A * sp.log(1 + A * t / v0)
xt, yt = xs.subs(ph, pht), ys.subs(ph, pht)
vel = sp.Matrix([sp.diff(xt, t), sp.diff(yt, t)])
acc = sp.Matrix([sp.diff(xt, t, 2), sp.diff(yt, t, 2)])
rap = sp.simplify(sp.sqrt(sp.simplify(vel.dot(vel))))
assert _cero(rap - (v0 + A * t))                           # v = v0 + a t  ->  a_t = a
assert _cero(sp.simplify(vel[0] * acc[1] - vel[1] * acc[0]) / rap - B)  # a_n = |v × a| / v = b
# caso a -> 0: circunferencia de radio v0^2/b
assert _cero(sp.limit(C, A, 0) - v0**2 / B)


def comprobaciones(c):
    """c(ejercicio, descripcion, valor, decimales) registra una comprobación."""
    # ---- p1 (propio): r(t) = 2t i + t^2 j + (t^3/3) k (SI), instante t = 1 s
    T = sp.symbols('T', nonnegative=True)
    r = sp.Matrix([2 * T, T**2, T**3 / 3])
    v = r.diff(T); acc = v.diff(T)
    assert _cero(v.dot(v) - (T**2 + 2)**2)           # |v| = t^2 + 2 para todo t
    v1, a1 = v.subs(T, 1), acc.subs(T, 1)
    vm = sp.sqrt(v1.dot(v1)); am = sp.sqrt(a1.dot(a1))
    at = v1.dot(a1) / vm
    an = (v1.cross(a1)).norm() / vm
    assert v1 == sp.Matrix([2, 2, 1]) and a1 == sp.Matrix([0, 2, 2])
    assert v1.cross(a1) == sp.Matrix([2, -4, 4])
    assert at == 2 and an == 2 and _cero(at**2 + an**2 - am**2)
    nu = (a1 - at * v1 / vm) / an
    assert nu == sp.Matrix([-2, 1, 2]) / 3
    c('p1', '|v(1)| = 3 m/s', vm, 0)
    c('p1', '|a(1)| = 2√2 ≈ 2,83 m/s²', am, 2)
    c('p1', 'a_t(1) = 2 m/s²', at, 0)
    c('p1', 'a_n(1) = 2 m/s²', an, 0)
    c('p1', 'ρ(1) = v²/a_n = 4,5 m', vm**2 / an, 1)

    # ---- p2 (propio): cardioide ρ = b(1 + cos θ), θ̇ = ω cte; b = 0,5 m, ω = 2 rad/s, θ = π/3
    b, w = sp.Rational(1, 2), 2
    th = w * T
    rho = b * (1 + sp.cos(th))
    t1 = sp.pi / 6                                         # θ = ω t = π/3
    rd, rdd = rho.diff(T), rho.diff(T, 2)
    vr, vt = rd.subs(T, t1), (rho * w).subs(T, t1)
    ar = (rdd - rho * w**2).subs(T, t1)
    atg = (2 * rd * w).subs(T, t1)                          # ρ θ̈ = 0
    # comprobación cruzando con cartesianas
    rc = sp.Matrix([rho * sp.cos(th), rho * sp.sin(th)])
    vc, ac = rc.diff(T).subs(T, t1), rc.diff(T, 2).subs(T, t1)
    urho = sp.Matrix([sp.cos(th), sp.sin(th)]).subs(T, t1); uth = sp.Matrix([-sp.sin(th), sp.cos(th)]).subs(T, t1)
    assert _cero(vc.dot(urho) - vr) and _cero(vc.dot(uth) - vt)
    assert _cero(ac.dot(urho) - ar) and _cero(ac.dot(uth) - atg)
    vmod = sp.sqrt(vr**2 + vt**2); amod = sp.sqrt(ar**2 + atg**2)
    assert _cero(vr + sp.sqrt(3) / 2) and vt == sp.Rational(3, 2) and ar == -4 and _cero(atg + 2 * sp.sqrt(3))
    assert _cero(vmod - sp.sqrt(3)) and _cero(amod - 2 * sp.sqrt(7))
    at2 = (vr * ar + vt * atg) / vmod
    an2 = sp.sqrt(amod**2 - at2**2)
    assert _cero(at2 + 1) and _cero(an2 - 3 * sp.sqrt(3))
    Rc = vmod**2 / an2
    assert _cero(Rc - sp.Rational(4, 3) * b * sp.cos(sp.pi / 6))  # radio de curvatura de la cardioide
    c('p2', 'ρ = 0,75 m', rho.subs(T, t1), 2)
    c('p2', '|ρ̇| = 0,866 m/s (ρ̇ = −0,866)', abs(vr), 3)
    c('p2', 'v_θ = ρθ̇ = 1,5 m/s', vt, 1)
    c('p2', '|v| = √3 ≈ 1,732 m/s', vmod, 3)
    c('p2', '|a_ρ| = 4 m/s² (a_ρ = −4)', abs(ar), 0)
    c('p2', '|a_θ| = 2√3 ≈ 3,464 m/s² (a_θ = −3,464)', abs(atg), 3)
    c('p2', '|a| = 2√7 ≈ 5,292 m/s²', amod, 3)
    c('p2', 'a_n = 3√3 ≈ 5,196 m/s²', an2, 3)
    c('p2', 'radio de curvatura ≈ 0,577 m', Rc, 3)

    # ---- p3 (propio): x = A cos ωt, y = B sen ωt; A = 3 m, B = 2 m, ω = 0,5 rad/s
    A_, B_, w = 3, 2, sp.Rational(1, 2)
    r = sp.Matrix([A_ * sp.cos(w * T), B_ * sp.sin(w * T), 0])
    v = r.diff(T); acc = v.diff(T)
    assert _cero((acc + w**2 * r).norm())                  # a = −ω² r: aceleración central
    va = sp.simplify(r.cross(v) / 2)
    assert va[0] == 0 and va[1] == 0 and _cero(va[2] - sp.Rational(A_ * B_, 2) * w)  # constante
    Tper = 2 * sp.pi / w
    assert _cero(va[2] * Tper - sp.pi * A_ * B_)           # área barrida en un periodo = área de la elipse
    # en polares: ½ ρ² θ̇ en t = 1 s
    rho2 = (r[0]**2 + r[1]**2).subs(T, 1)
    thd = 2 * va[2] / rho2
    thf = sp.atan2(r[1], r[0])
    assert _cero(sp.simplify(sp.diff(thf, T).subs(T, 1) - thd))
    c('p3', 'v_a = ½ABω = 1,5 m²/s', va[2], 1)
    c('p3', 'T = 2π/ω ≈ 12,57 s', Tper, 2)
    c('p3', 'área = πAB = 6π ≈ 18,85 m²', sp.pi * A_ * B_, 2)
    c('p3', 'v en (3,0) = Bω = 1,0 m/s', B_ * w, 1)
    c('p3', 'a en (3,0) = ω²A = 0,75 m/s²', w**2 * A_, 2)
    c('p3', 'ρ(1 s) ≈ 2,80 m', sp.sqrt(rho2), 2)
    c('p3', 'θ̇(1 s) ≈ 0,382 rad/s', thd, 3)

    # ---- p4 (propio, Práctica): hélice ρ = R, θ = ωt, z = c t; R = 2 m, ω = 3 rad/s, c = 4 m/s
    R4, w4, c4 = 2, 3, 4
    r = sp.Matrix([R4 * sp.cos(w4 * T), R4 * sp.sin(w4 * T), c4 * T])
    v = r.diff(T); acc = v.diff(T)
    v2 = sp.trigsimp(v.dot(v)); a2 = sp.trigsimp(acc.dot(acc))
    assert v2 == R4**2 * w4**2 + c4**2 and a2 == (R4 * w4**2)**2
    assert _cero(sp.trigsimp(v.dot(acc)))                   # a_t = 0
    cr = v.cross(acc); an4 = sp.sqrt(sp.trigsimp(cr.dot(cr))) / sp.sqrt(v2)
    assert _cero(an4 - R4 * w4**2)                          # a_n = |a| = Rω²
    Rc4 = v2 / an4
    assert _cero(Rc4 - R4 * (1 + sp.Rational(c4**2, R4**2 * w4**2)))
    c('p4', '|v| = √52 ≈ 7,211 m/s', sp.sqrt(v2), 3)
    c('p4', 'a_n = Rω² = 18 m/s²', an4, 0)
    c('p4', 'radio de curvatura ≈ 2,889 m', Rc4, 3)

    # ---- p5 (propio, Práctica): circunferencia R = 4 m, s(t) = t³ (SI), instante t = 2 s
    s5 = T**3; R5 = 4
    v5, at5 = s5.diff(T), s5.diff(T, 2)
    an5 = v5**2 / R5
    assert (v5.subs(T, 2), at5.subs(T, 2), an5.subs(T, 2)) == (12, 12, 36)
    c('p5', 'v(2) = 12 m/s', v5.subs(T, 2), 0)
    c('p5', 'a_n(2) = 36 m/s²', an5.subs(T, 2), 0)
    c('p5', '|a(2)| = √1440 ≈ 37,95 m/s²', sp.sqrt(at5**2 + an5**2).subs(T, 2), 2)
    c('p5', 'ángulo de a con v ≈ 71,57°', sp.deg(sp.atan(an5 / at5)).subs(T, 2), 2)
    t5 = sp.solve(sp.Eq(at5, an5), T)
    t5 = [x for x in t5 if x.is_positive][0]
    assert _cero(t5**3 - sp.Rational(8, 3))
    c('p5', 'a_t = a_n en t ≈ 1,387 s', t5, 3)

    # ---- «Encuentra el error» (partes/encuentra-error.html, se busca en la página)
    c('pagina', 'media vuelta R = 2 m en 4 s: rapidez media π/2 ≈ 1,571 m/s', sp.pi * 2 / 4, 3)
    rr = 2 * T; th = T
    ar3 = (rr.diff(T, 2) - rr * th.diff(T)**2).subs(T, 1); ath3 = (rr * th.diff(T, 2) + 2 * rr.diff(T) * th.diff(T)).subs(T, 1)
    assert (ar3, ath3) == (-2, 4)
    c('pagina', 'ρ = 2t, θ = t en t = 1 s: |a| = √20 ≈ 4,472 m/s²', sp.sqrt(ar3**2 + ath3**2), 3)

    # ---- interactivo triedro-helice (s6): R = 1,5 m, ω = 1 rad/s, k = c/(Rω) = 0,5 por defecto
    Rh, kh, wh = sp.Rational(3, 2), sp.Symbol('k', nonnegative=True), 1
    th = sp.Symbol('theta', real=True)
    r = sp.Matrix([Rh * sp.cos(th), Rh * sp.sin(th), kh * Rh * th])   # θ = ωt con ω = 1
    v = r.diff(th); acc = v.diff(th)
    N = sp.sqrt(1 + kh**2)
    tau = v / (Rh * N); nu = sp.Matrix([-sp.cos(th), -sp.sin(th), 0])
    assert _cero(sp.trigsimp(v.dot(v)) - (Rh * N)**2) and _cero((acc - Rh * nu).norm())
    assert _cero(sp.trigsimp((tau.cross(nu) - sp.Matrix([kh * sp.sin(th), -kh * sp.cos(th), 1]) / N).norm()))
    rho_h = sp.trigsimp(v.dot(v)) / Rh                                   # ρ = v²/a_n, a_n = Rω²
    assert _cero(rho_h - Rh * (1 + kh**2))
    c('pagina', 'hélice del interactivo, k = 0,5: ρ = 1,875 m', rho_h.subs(kh, sp.Rational(1, 2)), 3)
