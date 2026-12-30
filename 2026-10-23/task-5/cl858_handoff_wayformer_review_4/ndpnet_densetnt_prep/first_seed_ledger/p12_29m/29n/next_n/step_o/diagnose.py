import sys
from pathlib import Path
D=Path(__file__).resolve().parent
for f,token in [('check_o.py','sys=NS('),('keeper_n.py','need(sys.flags'),('records/check.txt','AttributeError')]:
    for i,line in enumerate((D/f).read_text(encoding='utf8').splitlines(),1):
        if token in line:print(f,i,line)
print('sys.flags',sys.flags)
print('sys.dont_write_bytecode',sys.dont_write_bytecode)
