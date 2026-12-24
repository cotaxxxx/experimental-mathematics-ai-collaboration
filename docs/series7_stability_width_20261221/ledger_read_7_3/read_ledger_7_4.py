# Read the 7-4 production ledger with the reader written for 7-3 (exact integer arithmetic; no bundle code).
# It only puts the 7-4 table under the names the reader expects; there are no answer-check cells and no edges in 7-4.
# usage: python3 -I ledger_read_7_3/read_ledger_7_4.py <ledger_primary.jsonl> <cells_primary.csv>
import sys,pathlib,tempfile,shutil,subprocess
L,C=sys.argv[1:3]; here=pathlib.Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
    d=pathlib.Path(d); shutil.copy(C,d/'cells_main.csv'); (d/'cells_check.csv').write_text('i,j,status\n'); (d/'edges_main.csv').write_text('i\n')
    sys.exit(subprocess.run([sys.executable,'-I',str(here/'read_ledger_7_3.py'),L,str(d),'0','1']).returncode)
