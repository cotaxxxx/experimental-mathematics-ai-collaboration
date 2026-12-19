from dep_transcription_6_2 import *
import mpmath as mp
bL1,bG1=betas_1L()
def solve(ns,nd,nv,g0,l0):
    sub={NS:ns,ND:nd,NV:nv}
    fL=sp.lambdify((G,L),bL1.subs(sub),'mpmath'); fG=sp.lambdify((G,L),bG1.subs(sub),'mpmath')
    sol=mp.findroot(lambda g,l:[fG(g,l),fL(g,l)],(g0,l0))
    g,l=sol
    J=sp.Matrix([[bL1,bG1]]).subs(sub).jacobian([L,G])
    Jn=sp.Matrix(J.subs({G:g,L:l})).evalf()
    M=sp.Matrix([[sp.diff(bL1,L),sp.diff(bL1,G)],[sp.diff(bG1,L),sp.diff(bG1,G)]]).subs(sub).subs({G:g,L:l}).evalf()
    th=[-x for x in M.eigenvals()]
    ets={k:float(v.subs(sub).subs({G:g,L:l})) for k,v in one.items()}
    return float(g),float(l),[complex(x) for x in th],ets
for args in [(0,0,0,0.77,0.01),(0,4,0,1.5,-0.6),(4,0,0,0.75,0.1),(4,22.5,12,1.76,-2.4),(0,0,12,0.35,0.2),(8,6,12,0.5,0.09)]:
    print(args[:3], solve(*args))
