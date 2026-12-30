"""E diagnostic. Only literal field labels and counts, no data values or target access."""
from pathlib import Path
import sys,hashlib
W=Path(__file__).resolve().parent
with (W/'records/inspect_format_j.txt').open('x',encoding='utf-8') as f:
    def pin():
        h=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        print('self observed',h,'expected',sys.argv[1],file=f,flush=True)
        if h!=sys.argv[1]:raise SystemExit('self')
    pin()
    lines=(W.parents[1]/'cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/DELIVERY_CL1017_20_DEV_INPUT_20261212.md').read_text(encoding='utf-8-sig').splitlines()
    for n in (33,63):
        a=lines[n-1].split(' | ')
        print('line',n,'column count',len(a),'label',repr(a[0]),'second label or table suffix',repr(a[1] if len(a)>2 else a[1][-7:]),file=f)
    print('parser source',[s for s in (W/'bindings_j.py').read_text(encoding='utf-8').splitlines() if 'c11=' in s or 'build claim' in s],file=f)
    pin()
print('format only')
