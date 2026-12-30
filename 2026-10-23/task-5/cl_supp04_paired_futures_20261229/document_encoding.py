"""Print raw stream metadata and the recorded source character, without invoking the formatter or tests."""
from pathlib import Path
import sys,os
p=Path(__file__).resolve().parent
print('stdout',sys.stdout.encoding,sys.stdout.errors)
print('sys.flags',sys.flags)
print('PYTHONIOENCODING',os.environ.get('PYTHONIOENCODING'))
print('source statement',ascii((p/'document_repair.py').read_text('utf8').splitlines()[50]))
line=(p/'HANDOFF_29J_B3_FIXED.md').read_text('utf8').splitlines()[30]
doc=p.parent/line.split(' | ')[2][3:]
row=doc.read_text('utf8').splitlines()[244]
print('row path',ascii(str(doc)),245)
print('row[161]',ascii(row[161]),hex(ord(row[161])),row[161].encode('utf8').hex())
print('raw row',ascii(row))
print('first effort',ascii((p/'records/prepare_fixed_r2.txt').read_text('utf8').splitlines()[-6:]))
print('local target directory exists',(p/'records/fixed_r2').exists())
print('matched names',[f.name for f in p.glob('*HANDOFF_29J_B3_FIXED*')])
