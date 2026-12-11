# Auditor's own transcription of the formulas written in Muse's solver.py (batch_FJ, krawczyk), typed by the auditor
# to locate the wrongful exclusion of box 85. Not Muse's file; no import from the bundle.
import numpy as np
from mpmath import mp
mp.dps = 30
PI = np.pi; N = 6; m = 5; delta = 2*PI/(3*N)
fpm = lambda t: mp.cos(t) + 1/(4*mp.sin(t/2)**3) - 1/(8*mp.sin(t/2))
THA = float(mp.findroot(fpm, 1.89)); THA_LO, THA_HI = THA-1e-15, THA+1e-15
FMAX = float(mp.sin(THA) - mp.cos(THA/2)/(4*mp.sin(THA/2)**2)) + 1e-15
def f_pt(t): return np.sin(t) - np.cos(t/2)/(4*np.sin(t/2)**2)
def fp_pt(t): s = np.sin(t/2); return np.cos(t) + 1/(4*s**3) - 1/(8*s)
def out(lo, hi, w=1e-13): return np.nextafter(lo, -np.inf)-w, np.nextafter(hi, np.inf)+w
def f_range(a, b):
    fa, fb = f_pt(a), f_pt(b); lo = np.minimum(fa, fb)-1e-12; hi = np.maximum(fa, fb)+1e-12
    hi = np.where((a <= THA_HI) & (b >= THA_LO), np.maximum(hi, FMAX), hi)
    lo = np.where((a <= 2*PI-THA_LO) & (b >= 2*PI-THA_HI), np.minimum(lo, -FMAX), lo)
    return out(lo, hi)
def fp_range(a, b):
    pa, pb = fp_pt(a), fp_pt(b); lo = np.minimum(pa, pb)-1e-12; hi = np.maximum(pa, pb)+1e-12
    lo = np.where((a <= PI) & (b >= PI), np.minimum(lo, -7/8), lo); return out(lo, hi)
LO = np.array([[0.3490658503988659]*5]); HI = np.array([[1.3962634015954636, 1.3962634015954636, 2.443460952792061, 2.443460952792061, 2.443460952792061]])
B = 1
glo = np.concatenate([LO, np.maximum(delta, 2*PI-HI.sum(1, keepdims=True))], axis=1)
ghi = np.concatenate([HI, np.minimum(2*PI-(N-1)*delta, 2*PI-LO.sum(1, keepdims=True))], axis=1)
Plo = np.concatenate([np.zeros((B, 1)), np.cumsum(glo, axis=1)], axis=1)
Phi = np.concatenate([np.zeros((B, 1)), np.cumsum(ghi, axis=1)], axis=1)
dlo = np.zeros((B, N, N)); dhi = np.zeros((B, N, N))
for i in range(N):
    for j in range(N):
        if j > i:
            dlo[:, i, j] = Plo[:, j]-Plo[:, i]; dhi[:, i, j] = np.minimum(Phi[:, j]-Phi[:, i], 2*PI-(Plo[:, N]-(Plo[:, j]-Plo[:, i])))
        elif j < i:
            dlo[:, i, j] = 2*PI-(Phi[:, i]-Phi[:, j]); dhi[:, i, j] = 2*PI-(Plo[:, i]-Plo[:, j])
dlo = np.clip(dlo, delta, 2*PI-delta); dhi = np.clip(dhi, delta, 2*PI-delta); dhi = np.maximum(dhi, dlo)
flo, fhi = f_range(dlo, dhi); plo, phi = fp_range(dlo, dhi)
for i in range(N): flo[:, i, i] = fhi[:, i, i] = plo[:, i, i] = phi[:, i, i] = 0
Flo, Fhi = out(flo[:, 1:].sum(2), fhi[:, 1:].sum(2))
print("transcribed Fint:", np.round(np.stack([Flo[0], Fhi[0]], 1), 3).tolist())
print("pair ranges (i,j) dlo..dhi where suspicious:")
for i in range(N):
    for j in range(N):
        if i != j: print(f"  ({i},{j}) [{dlo[0,i,j]:.4f}, {dhi[0,i,j]:.4f}]  f in [{flo[0,i,j]:.3f}, {fhi[0,i,j]:.3f}]")
dAlo = plo.copy(); dAhi = phi.copy()
for i in range(N):
    dAlo[:, i, i] = -phi[:, i].sum(1); dAhi[:, i, i] = -plo[:, i].sum(1)
Jint = np.zeros((B, m, m, 2))
for t in range(m):
    Jint[:, :, t, 0] = dAlo[:, 1:, t+1:].sum(2); Jint[:, :, t, 1] = dAhi[:, 1:, t+1:].sum(2)
Jint[..., 0], Jint[..., 1] = out(Jint[..., 0], Jint[..., 1])
print("Jint lo>hi anywhere:", bool(np.any(Jint[..., 0] > Jint[..., 1])))
# centre as written
X = HI.copy(); over = np.array([False]); print("centre forced to the upper corner HI (batch bug hypothesis); sum", X.sum())
if over.any():
    t = np.ones(B); t[over] = (2*PI-delta-LO[over].sum(1))/(HI-LO)[over].sum(1); X = LO + t[:, None]*(HI-LO)
gaps = np.concatenate([X, 2*PI-X.sum(1, keepdims=True)], axis=1); a = np.concatenate([np.zeros((B, 1)), np.cumsum(gaps[:, :-1], axis=1)], axis=1)
Fx = np.zeros((B, m)); dA = np.zeros((B, N, N))
for i in range(N):
    for j in range(N):
        if j == i: continue
        d = (a[:, j]-a[:, i]) % (2*PI)
        if i >= 1: Fx[:, i-1] += f_pt(d)
        dA[:, i, j] += fp_pt(d); dA[:, i, i] -= fp_pt(d)
Jx = np.zeros((B, m, m))
for t in range(m): Jx[:, :, t] = dA[:, 1:, t+1:].sum(2)
Y = np.linalg.inv(Jx)
Ylo, Yhi = out(Y-1e-12, Y+1e-12); Fxlo, Fxhi = out(Fx-1e-12, Fx+1e-12)
def imul(Alo, Ahi, Blo, Bhi):
    P = [Alo*Blo, Alo*Bhi, Ahi*Blo, Ahi*Bhi]; return np.minimum.reduce(P), np.maximum.reduce(P)
plo_, phi_ = imul(Ylo[:, :, :, None], Yhi[:, :, :, None], Jint[:, None, :, :, 0], Jint[:, None, :, :, 1])
YJlo, YJhi = out(plo_.sum(2), phi_.sum(2))
Alo, Ahi = -YJhi, -YJlo
for r in range(m): Alo[:, r, r] += 1; Ahi[:, r, r] += 1
plo2, phi2 = imul(Ylo, Yhi, Fxlo[:, None, :].repeat(m, axis=1), Fxhi[:, None, :].repeat(m, axis=1))
base_lo, base_hi = out(X-phi2.sum(2), X-plo2.sum(2))
dl, dh = LO-X, HI-X
prods = np.stack([Alo*dl[:, None, :], Alo*dh[:, None, :], Ahi*dl[:, None, :], Ahi*dh[:, None, :]])
Klo, Khi = out(base_lo+prods.min(0).sum(2), base_hi+prods.max(0).sum(2))
print("transcribed K:", np.round(np.stack([Klo[0], Khi[0]], 1), 3).tolist())
print("k_excl:", bool(np.any(Khi < LO) or np.any(Klo > HI)))
print("Fx:", np.round(Fx, 4), " Jx row sums sample:", np.round(Jx[0, 4], 3))
