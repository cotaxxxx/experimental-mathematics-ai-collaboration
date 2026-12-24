# Figure 1 of 7-4 from the certified tables (primary bundle). usage: python3 fig_7_4.py ja|en [output folder]
import csv,sys,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
l=sys.argv[1]; J=l=='ja'; plt.rcParams['font.family']='Noto Sans CJK JP' if J else 'DejaVu Sans'; plt.rcParams['axes.unicode_minus']=False
A={}
for r in csv.DictReader(open('result_7_4/primary/cells_primary.csv')): A.setdefault(int(r['k']),[]).append((float(r['v_lo'])+float(r['v_hi']))/2)
k=sorted(A); n=[2/3+4*i/3 for i in k]; V=[A[i][1] for i in k]; bg='#fcfcfb'
f,(a,b)=plt.subplots(1,2,figsize=(11.5,4.9),facecolor=bg,gridspec_kw=dict(width_ratios=[1.9,1],wspace=.24))
for x in (a,b):
    x.set_facecolor(bg); x.grid(color='#e6e5e1',lw=.7); x.set_axisbelow(True); x.set_yscale('log'); x.set_ylim(.003,80)
    for s in ('top','right'): x.spines[s].set_visible(False)
a.axvspan(-14.7,14.7,color='#f3d9a4',alpha=.55,lw=0); a.plot(n,V,'o',ms=4.6,color='#2a78d6',mec=bg,mew=.6)
i=V.index(min(V)); a.plot(n[i],V[i],'o',ms=10,color='#d4562a',mec=bg,mew=1.4); a.annotate('0.0061',(n[i],V[i]),(n[i]+7,V[i]*.9))
j=k.index(5); a.plot(n[j],V[j],'o',ms=8,color='#0b0b0b',mec=bg,mew=1.2); a.annotate('0.103 (7-3)',(n[j],V[j]),(n[j]+12,V[j]*.55),arrowprops=dict(arrowstyle='-',color='#888'))
a.text(0,45,'7-3 の範囲' if J else 'range of 7-3',ha='center',color='#5c4a1c',fontsize=9)
a.set_xlabel('流束 $n_1$' if J else 'Flux $n_1$'); a.set_ylabel('最初の正の V（$10^{-36}M_4^4$）' if J else 'First positive V ($10^{-36}M_4^4$)'); a.set_title('列ごとの、最初の正のエネルギー' if J else 'First positive energy in each column',loc='left',fontsize=12)
L=range(1,101); N=[2*x for x in L]; mn=[min(A[i][1] for i in k if -x<=i<x) for x in L]; ex=[1/sum(1/(A[i][1]-A[i][0]) for i in k if -x<=i<x) for x in L]
b.set_xscale('log'); b.plot(N,ex,color='#8a8984',lw=2,ls='--',label='無作為に当たると仮定した大きさ' if J else 'scale expected if hits are random'); b.step(N,mn,where='post',color='#d4562a',lw=2.2,label='見つかった最小' if J else 'smallest found')
b.axvline(22,color='#c9a24a',lw=1); b.text(20.5,.0036,'7-3',color='#5c4a1c',fontsize=9,ha='right'); b.set_xticks([2,10,50,200]); b.set_xticklabels(['2','10','50','200']); b.minorticks_off(); b.set_xlabel('列の数（内側から）' if J else 'Number of columns (from the center)'); b.set_title('列を増やすと、最小は小さくなる' if J else 'More columns, smaller minimum',loc='left',fontsize=12); b.legend(frameon=False,fontsize=9,loc='upper right')
f.savefig((sys.argv[2] if len(sys.argv)>2 else 'note_7_4/figure_7_4')+f'/fig_7_4_{l}.png',dpi=150,bbox_inches='tight')
