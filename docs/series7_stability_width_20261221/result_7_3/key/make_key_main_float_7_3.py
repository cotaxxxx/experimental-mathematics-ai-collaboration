import sys,math; sys.argv=['x','0']
exec(open('/home/claude/p73/cont73.py').read().split("def follow")[0])
P.J=P.lattice(2200.)
ALL={}
# 1) independent evaluation of the self-contained formula V = 8(2pi)^8 (T-D)/(XYUVFWZ)
def Vself(L,d,n1,n2,g,cut=1500.):
    X,Y,U_,V_,F,W,Z=L; dx,dy,dw=d; pi=math.pi; q=(2*pi)**3
    a=4*F/(X*Y); l=8*q/(U_*V_*F*Z); r1=q*n1/(X*V_*W*Z); r2=q*n2/(Y*U_*W*Z); r3=q*g/(X*Y*F*Z)
    T=((a-l)**2+l*l*(dx*dx+dy*dy+dw*dw)+(r1-l*dw*dx)**2+(r2+l*dw*dy)**2+(r3-l*dx*dy)**2)/4+2*q/Z/(3*(X*U_)**2)
    C=64*(2*pi)**8*math.gamma(5.5)/pi**5.5
    h=lambda A:np.arange(-math.ceil(cut/A)-.5,math.ceil(cut/A)+1,1.)
    S=0.
    for s in h(W):
        for t in np.arange(-30.5,31):
            f=F*(t-5*s/6)+dw*W*s; b=f*f+(W*s)**2
            if b>cut*cut: continue
            u,v,z=np.meshgrid(h(U_),h(V_),h(Z),indexing='ij'); r=b+(U_*u)**2+(V_*v)**2+(Z*z)**2; S+=(r[r<=cut*cut]**-5.5).sum()
    return 8*(2*pi)**8*(T-C*S)/np.prod(L)
y=np.zeros(10); y[7:]=[8.83e-8,9.946e-6,-6.0395e-4]
s=ok(y,79966,2/3,2/3); L=P.L0*np.exp(s[0][:7])
# 2) negative side: follow down to the lower end of the range for all rows
n1s=[2/3+4*(i-11)/3 for i in range(22)]
tot=dict(N=0,P=0,X=0)
for side in (range(11,22),range(10,-1,-1)):
    y=s[0]; g0=79930.
    for i in side:
        c=6 if i%2 else 2; m=None
        for dg in range(0,-420,-15):
            m=ok(y,g0+dg,n1s[i],2/3)
            if m and m[1]>20: break
        st={}; js=round((g0+dg-78800-c)/8)
        for sg in (-1,1):
            yy=m[0]; j=js if sg==1 else js-1
            while 0<=j<184:
                q=ok(yy,78800+8*j+c,n1s[i],2/3)
                if not q: break
                st[j]=q[1]; yy=q[0]; ev=q[2]; j+=sg
        a=dict(N=sum(v<0 for v in st.values()),P=sum(v>0 for v in st.values())); a['X']=184-len(st)
        ALL[i]=st
        for k in a: tot[k]+=a[k]
        print('n1=%.3f'%n1s[i],a,'j',min(st),max(st),'V(min j) %.1f'%st[min(st)],'closest |V| %.3f'%min(map(abs,st.values())),'max |x|',flush=True)
        y=m[0]; g0=g0+dg
print(tot)

import csv
w=csv.writer(open('/home/claude/seal73/key_main_float_7_3.csv','w',newline=''),lineterminator='\n'); w.writerow(['i','j','label','v_e-36'])
for i in range(22):
    for j in range(184):
        v=ALL[i].get(j); w.writerow([i,j,'X' if v is None else 'P' if v>0 else 'N','' if v is None else '%.4f'%v])
