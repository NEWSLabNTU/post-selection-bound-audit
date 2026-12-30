from pathlib import Path
import difflib
d=Path(__file__).resolve().parent
a=(d/'records/draft_writer29.txt').read_text(encoding='utf-8-sig')
b=(d/'writer29_e1.js').read_text(encoding='utf-8-sig')
print(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),'draft_writer29.txt','writer29_e1.js')))
print('one closing bracket only observed',b==a.rstrip()+')\n','expected',True)
if b!=a.rstrip()+')\n':raise SystemExit(1)
print('RESULT: PASS')
