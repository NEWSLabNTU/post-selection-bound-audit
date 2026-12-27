from pathlib import Path
import hashlib,sys
s=Path(__file__).resolve()
d=s.parent
with (d/'scan_bytes.txt').open('x',encoding='utf8') as out:
    def show(*x):print(*x,file=out,flush=True)
    show('script',hashlib.sha256(s.read_bytes()).hexdigest(),sys.version)
    b=(d/'scan_resource_stop.py').read_bytes()
    show('bytes',len(b),'utf8 decoded chars',len(b.decode('utf8')))
    for i,line in enumerate(b.splitlines(),1):
        if i in (55,56):
            show(i,len(line),'utf8',len(line.decode('utf8')))
            show('nonASCII',[(k,v) for k,v in enumerate(line) if v>127])
            for j in (1022,1023,2046,2047,3070,3071,4094,4095,5118,5119,6142,6143):
                show('offset',j,repr(line[j-2:j+4]))
    show('script',hashlib.sha256(s.read_bytes()).hexdigest())
