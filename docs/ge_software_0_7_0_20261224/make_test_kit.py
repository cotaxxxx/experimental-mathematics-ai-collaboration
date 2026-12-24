# Build GE_0_7_0_test.zip for the research PC. usage: python3 -I make_test_kit.py <docs_dir> <ge060.zip> <ge070.zip> <old_ledgers.zip> <out.zip>
import hashlib,pathlib,sys,zipfile
D,a,b,o,out=map(pathlib.Path,sys.argv[1:6]); R=lambda p:(D/p).read_bytes(); h=lambda x:hashlib.sha256(x).hexdigest()
F={'geoenclosure-0.6.0.zip':a.read_bytes(),'geoenclosure-0.7.0.zip':b.read_bytes(),'old_ledgers.zip':o.read_bytes(),'fuzz_ge_0_7_0.py':R('ge_software_0_7_0_20261224/fuzz_ge_0_7_0.py'),'fuzz_ge_0_6_0_cover.py':R('ge_software_0_6_0_20261220/fuzz_ge_0_6_0_cover.py'),'fuzz_ge_0_5_0.py':R('ge_software_0_5_0_20261220/fuzz_ge_0_5_0.py'),'compat_ge_0_5_0.py':R('ge_software_0_5_0_20261220/compat_ge_0_5_0.py')}
M='ge_software_0_7_0_20261224/manual/'; F['guide.md']=R(M+'GeoEnclosure_software_1.1_Guide_JA.md'); F['run_guide_examples.py']=R(M+'run_guide_examples.py')
F['SHA256SUMS.txt']=''.join(f'{h(v)}  {k}\n' for k,v in sorted(F.items())).encode()
Z={'GE_0_7_0_test/kit/'+k:v for k,v in F.items()}; Z['GE_0_7_0_test/run_tests_0_7_0.py']=R('ge_software_0_7_0_20261224/run_tests_0_7_0.py')
with zipfile.ZipFile(out,'w') as z:
    for k in sorted(Z):
        i=zipfile.ZipInfo(k,(2026,12,24,0,0,0)); i.create_system=3; i.external_attr=0o100644<<16; i.compress_type=8; z.writestr(i,Z[k])
x=out.read_bytes(); print(h(x),len(x),out.name)
