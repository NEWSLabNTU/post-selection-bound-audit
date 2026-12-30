from pathlib import Path
import sys,hashlib
src=Path(__file__).resolve()
rec=src.parent
f=rec/'plan28.py'
with (rec/'raw_chunks28.txt').open('x',encoding='utf8') as g:
    def show(*a): print(*a,file=g,flush=True)
    show('script',hashlib.sha256(src.read_bytes()).hexdigest())
    raw=f.read_bytes()
    lines=raw.splitlines(True)
    show('bytes',len(raw),'physical lines',len(lines),'sha',hashlib.sha256(raw).hexdigest())
    l=lines[-1]
    show('last offset',len(raw)-len(l),'length',len(l),'last physical text',repr(l.decode('utf8')))
    show('last line bytes',l.hex())
    for k in range(1,9):
        for x in (k*511,k*512,k*512-1,k*512-len(raw)+len(l),k*512-1-len(raw)+len(l)):
            if x>=1 and x<=len(l):
                show('at',x,l[x-6:x].hex(),l[x:x+6].hex())
    for i in range(1,len(l)):
        if l[i-1]==0xe5:show('e5 ends fragment at',i,'left',l[i-7:i].hex(),'right',l[i:i+6].hex(),'bytes from end',len(l)-i)
    show('editor output bytes',len((rec/'first_editor_output28.json').read_bytes()))
    show('script after',hashlib.sha256(src.read_bytes()).hexdigest())
