from pathlib import Path
import sys
D=Path(__file__).resolve().parent
with (D/'records/diagnosis.txt').open('x',encoding='utf8',newline='\n') as o:
    for f in ['preflight.template','test_request.py','records/request.txt']:
        for n,s in enumerate((D/f).read_text(encoding='utf8').splitlines(),1):
            if 'sys.' in s or 'flags=' in s or 'identity()' in s or '44,' in s or 'ok rc' in s:
                print(f,n,s,file=o)
    print('sys.dont_write_bytecode',sys.dont_write_bytecode,file=o)
    print('sys.flags.dont_write_bytecode',sys.flags.dont_write_bytecode,file=o)
