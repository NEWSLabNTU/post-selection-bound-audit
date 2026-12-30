from pathlib import Path
import hashlib,sys
src=Path(__file__).resolve()
rec=src.parent
with (rec/'diag_editor28.txt').open('x',encoding='utf8') as g:
    def show(*a):print(*a,file=g,flush=True)
    show('script',hashlib.sha256(src.read_bytes()).hexdigest())
    show('runtime',sys.version,sys.executable)
    b=(rec/'plan28.py').read_bytes()
    show('size',len(b),'sha',hashlib.sha256(b).hexdigest())
    show('raw header',repr(b[:125]))
    for n,l in enumerate(b.splitlines(keepends=True),1):
        if n>81 or len(l)>900:
            show('line',n,'length',len(l),'raw prefix',repr(l[:80]),'raw tail',repr(l[-90:]))
            for m in (511,1023,2047,4095,8191):
                if len(l)>=m:show('split at',m,'before',repr(l[m-6:m]),'after',repr(l[m:m+6]))
            if n==83:show('raw line hex',l.hex())
    try:show('utf8 decoded length',len(b.decode('utf8')))
    except UnicodeError as ex:show('utf8 error',ex,ex.start,ex.end,repr(b[ex.start-8:ex.end+8]))
    for d in (rec,rec.parent):
        show('Get-ChildItem -LiteralPath',str(d),'-Name -File')
        show('names',sorted(f.name for f in d.iterdir() if f.is_file()))
    show('raw first output', (rec/'first_editor_output28.json').read_text(encoding='utf8'))
    show('script after',hashlib.sha256(src.read_bytes()).hexdigest())
