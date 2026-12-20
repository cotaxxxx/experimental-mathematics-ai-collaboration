import sys, importlib.util, csv
spec = importlib.util.spec_from_file_location("f65", "/home/claude/out_6_5_key/float_6_5.py")
f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
M = {(int(r['i']),int(r['j'])): r for r in csv.DictReader(open('M_check.csv'))}
G = {(int(r['i']),int(r['j'])): r for r in csv.DictReader(open('G_check.csv'))}
cells=[(4,47),(5,47),(5,48),(5,49),(5,50),(5,51),(5,52),(6,52),(6,53),(6,54),(6,55),(6,56),(6,57),(7,57),(7,58),(7,59),(7,60),(7,61),(7,62),(8,62),(8,63)]
for (i,j) in cells:
    tups=set()
    for s in range(9):
        for t in range(9):
            w=(i+s/8)/40; a=5*(j+t/8)/256
            tups.add(tuple(f.tuple_float(w,a,0.0)))
    print((i,j),'float tuples on 9x9 grid:',sorted(tups),'| Muse',M[(i,j)]['status'],'| Gemini',G[(i,j)]['status'],G[(i,j)]['reason'])
