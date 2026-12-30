"""Display the frozen artificial encoder's representation only. No adapter call."""
from pathlib import Path
import ast
import numpy as np
import struct,json
D=Path(__file__).resolve().parent
s=(D/'verify_site_l.py').read_text(encoding='utf-8')
wire_code=next(n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name=='wire')
exec(compile(ast.Module(body=[wire_code],type_ignores=[]),str(D/'verify_site_l.py'),'exec'))
with (D/'records/pair_raw_l.txt').open('x',encoding='utf-8',newline='\n') as o:
    for i in (148,248):print(i,s.splitlines()[i-1],file=o)
    for v in ({'pass':True},{'pass':None}):
        print(repr(wire(v)[8:]),file=o)
    print((D/'records/verify_site_l.txt').read_text(encoding='utf-8').splitlines()[-1],file=o)
    print((D/'records/pair_raw_l.txt').name)
