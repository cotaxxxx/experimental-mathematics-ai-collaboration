# exact key for the 7-3 check model. V=A t^6 - B t^7 + C t^8. Integers only.
import csv,sys
rows=[];cnt={}
for i in range(22):
    for j in range(184):
        C=100000+1000*i; B=2*C; A=C+20*j-600
        f=49*B*B-192*A*C; v=4*A*C-B*B
        s='FOLD' if f==0 else 'X' if f<0 else 'P' if v>0 else 'N' if v<0 else 'ZERO'
        rows.append((i,j,A,B,C,s)); cnt[s]=cnt.get(s,0)+1
w=csv.writer(open(sys.argv[1],'w',newline=''),lineterminator='\n'); w.writerow('i j A B C label'.split()); w.writerows(rows); print(cnt,[r for r in rows if r[5]=='FOLD'])
