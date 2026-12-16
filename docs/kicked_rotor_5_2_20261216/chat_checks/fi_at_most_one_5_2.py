"""Grid check of the lemma in section 2 of Experiment 5-2 (chat, 2026-12-17). Not evidence; the lemma is proved in the note.
For c = 3/2 and (K, L) on an 81 x 81 grid of [0, 2]^2, on 20,000 angles: the set {f' < -4} has at most one component
and holds at most one sign change of f. Also prints the constants of the proof. Usage: python3 -I fi_at_most_one_5_2.py (needs NumPy)."""
import math
import numpy as np
print('lower half: min of 6c^2 + 2c - 3 on [-1, 0] =', min(6*c*c + 2*c - 3 for c in np.linspace(-1, 0, 200001)), '(-19/6)')
t = (2*math.sqrt(2) - 4) / 3
print('cos 2theta <', t, '; I = (%.4f pi, %.4f pi)' % (0.5*math.acos(t)/math.pi, 1 - 0.5*math.acos(t)/math.pi))
print("(f')'' > 16 - 10 sqrt 2 =", 16 - 10*math.sqrt(2))
th = np.linspace(0, 2*np.pi, 20001)[:-1]
comps_max = zeros_max = 0
for K in np.linspace(0, 2, 81):
    for L in np.linspace(0, 2, 81):
        f = K*np.sin(th) + L*np.cos(th) + 1.5*np.sin(2*th)
        fp = K*np.cos(th) - L*np.sin(th) + 3*np.cos(2*th)
        s = fp < -4
        comps_max = max(comps_max, int(np.sum(s & ~np.roll(s, 1))))
        zeros_max = max(zeros_max, int(np.sum((np.sign(f) != np.sign(np.roll(f, -1))) & s)))
print("max components of {f' < -4}:", comps_max, '; max sign changes of f inside:', zeros_max)
