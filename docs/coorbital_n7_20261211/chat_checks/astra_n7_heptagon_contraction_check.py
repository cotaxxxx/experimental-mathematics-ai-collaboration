"""chat audit: is the Krawczyk contraction failure of the regular heptagon at radius 2^-16 turn in Astra's naive
chart A (6 angles, satellite 0 fixed at angle 0) genuine? Own float computation with outward margins (NOT a proof),
compared with the reflection chart O (3 free angles of a symmetric configuration with satellite 0 on the axis).
Measures ||I - C J(X)||_inf (upper bound), C = inverse of the midpoint Jacobian, for radii 2^-14 .. 2^-20 turn."""
import numpy as np
PI = np.pi
def fp(t):
    t = np.mod(t, 2*PI); s = np.sin(t/2); return np.cos(t) + 1/(4*s**3) - 1/(8*s)
def fprange(a, b):
    v = [fp(a), fp(b)] + ([-7/8] if a < PI < b else []); e = 1e-12*(1+max(map(abs, v))); return min(v)-e, max(v)+e
N = 7
def jac_A(alpha_lo, alpha_hi):
    """equations i=1..6 (sum_j f(a_j-a_i)=0), unknowns a_1..a_6, a_0=0. interval entries."""
    lo = np.concatenate(([0.0], alpha_lo)); hi = np.concatenate(([0.0], alpha_hi))
    Jl = np.zeros((6, 6)); Jh = np.zeros((6, 6))
    for i in range(1, N):
        for j in range(N):
            if j == i: continue
            dl, dh = lo[j]-hi[i], hi[j]-lo[i]
            dl, dh = np.mod(dl, 2*PI), np.mod(dl, 2*PI) + (dh-dl)
            pl, ph = fprange(dl, dh)
            if j >= 1: Jl[i-1, j-1] += pl; Jh[i-1, j-1] += ph
            Jl[i-1, i-1] -= ph; Jh[i-1, i-1] -= pl
    return Jl, Jh
def jac_O(b_lo, b_hi):
    """symmetric config: a_0=0, a_k=b_k, a_{7-k}=-b_k (k=1..3); equations for satellites 1,2,3. interval entries."""
    def angles(b): return [0.0, b[0], b[1], b[2], -b[2], -b[1], -b[0]]
    # dF_i/db_k by interval: F_i = sum_j f(a_j - a_i); a_j depends on b with sign s_j(k)
    sign = {1: (0, 1), 2: (1, 1), 3: (2, 1), 4: (2, -1), 5: (1, -1), 6: (0, -1)}
    lo = angles(b_lo); hi = angles(b_hi)
    Jl = np.zeros((3, 3)); Jh = np.zeros((3, 3))
    for r, i in enumerate((1, 2, 3)):
        for j in range(N):
            if j == i: continue
            # interval of a_j - a_i
            aj = (lo[j], hi[j]) if j in (0, 1, 2, 3) else (-b_hi[sign[j][0]], -b_lo[sign[j][0]])
            ai = (lo[i], hi[i])
            dl, dh = aj[0]-ai[1], aj[1]-ai[0]; d0 = np.mod(dl, 2*PI); pl, ph = fprange(d0, d0+(dh-dl))
            for k in range(3):
                c = (sign[j][1] if j != 0 and sign[j][0] == k else 0) - (1 if k == r else 0)
                if c > 0: Jl[r, k] += c*pl; Jh[r, k] += c*ph
                elif c < 0: Jl[r, k] += c*ph; Jh[r, k] += c*pl
    return Jl, Jh
def bound(Jl, Jh):
    Jm = (Jl+Jh)/2; C = np.linalg.inv(Jm); n = len(Jm)
    Cp, Cn = np.maximum(C, 0), np.minimum(C, 0)
    pl = Cp@Jl + Cn@Jh; ph = Cp@Jh + Cn@Jl
    Ml, Mh = np.eye(n)-ph, np.eye(n)-pl
    return np.max(np.sum(np.maximum(np.abs(Ml), np.abs(Mh)), axis=1)), np.linalg.cond(Jm)
c = 2*PI/7
for e in (14, 16, 18, 20):
    r = 2*PI*2.0**-e
    a = np.array([k*c for k in range(1, 7)])
    bA, kA = bound(*jac_A(a-r, a+r))
    b = np.array([c, 2*c, 3*c])
    bO, kO = bound(*jac_O(b-r, b+r))
    print(f"radius 2^-{e} turn: chart A ||I-CJ||inf <= {bA:.4f} (cond {kA:.1f}); chart O <= {bO:.4f} (cond {kO:.1f})")
