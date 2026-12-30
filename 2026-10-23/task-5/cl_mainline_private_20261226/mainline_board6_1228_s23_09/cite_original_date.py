# -*- coding: utf-8 -*-
"""Editorial metadata only: preserve the original timestamp in its own source.
The v6 gate refused the inherited literal time on r6 line 10.
Keep that draft and receipt unchanged. Refer directly to the earlier time.
Do not restamp it with the current time. Only old attribution + C84 may differ.
"""
from pathlib import Path
from hashlib import sha256
from difflib import unified_diff
here = Path(__file__).resolve().parent
r6 = here / 'MAINLINE_BOARD_6_20261228_r6.md'
old = here.parents[1] / r'cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md'
target = here / 'MAINLINE_BOARD_6_20261228_r6_2.md'
for f,h in [(r6,'0d52714604f3f0abaadcb2e5f96583be3660dc7406962f35c00adf94de525c1b'),
            (old,'219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506'),
            (here/'records'/'boardgate.txt','9ea8c1970197b5a7eb61ee75b8eae71f6ed45f197f9b287320f812ac6f6cc697')]:
    observed=sha256(f.read_bytes()).hexdigest()
    print(f.name,'observed',observed,'expected',h)
    assert observed==h
a=r6.read_text('utf-8').splitlines()
b=a[:]
print('historical attribution match observed',a[9]==old.read_text('utf-8-sig').splitlines()[4],'expected True')
assert a[9]==old.read_text('utf-8-sig').splitlines()[4]
b[9]='第五版署名与写作时刻见原件第 5 行 [C84]。'+a[9].split('。',1)[1].replace('（同目录 ','（与第五版原件同目录 ')
b.insert(-1,r'C84 | line | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 5 | contains "主线总表（二）（Claude 对话）"')
print('new document exists observed',target.exists(),'expected False')
assert not target.exists()
with target.open('xb') as f:
    f.write(('\n'.join(b)+'\n').encode())
r=target.read_text('utf-8').splitlines()
print('unchanged except historical note and citation observed',r[:9]+r[10:-2]+r[-1:]==a[:9]+a[10:],'expected True')
assert r[:9]+r[10:-2]+r[-1:]==a[:9]+a[10:]
print('\n'.join(unified_diff(a,r,n=0,lineterm='')))
print('final board',target.name,sha256(target.read_bytes()).hexdigest())
