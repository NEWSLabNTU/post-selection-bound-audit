"""Point locations in ordinary program text only. No imports from packages."""
import base64, io, re, zipfile
from pathlib import Path
d=Path(__file__).resolve().parent
root=d.parents[1]
def put(name,b,terms):
    for n,row in enumerate(b.decode('utf8').splitlines(),1):
        if len(row)>220 or not re.search(terms,row) or re.search('token|credential|secret|password|/home/|/mnt/',row,re.I):
            continue
        row=re.sub('[0-9a-fA-F]{24,}', '<id>', row)
        print(name,n,row[:185],file=out)

with (d/'records/locate.txt').open('x',encoding='utf8',newline='\n') as out:
    src=root/'cl1328_keyan10/wf'
    lines=(src/'dispatch28.sh').read_bytes().splitlines()
    for n,name in [(12,'handler27'),(15,'receive27'),(24,'invoke'),(27,'wait')]:
        put(name,base64.b64decode(lines[n-1],validate=True),
            r'^def |\.py|\.sh|\.code|recipient|receive27|prepare|manifest|bound|envelope|grant28|sha256|\.exit|^ *return ')
    blob=(src/'cpu28/inactive28.sh').read_bytes().split(b"<<'STAGE24'")[1].splitlines()[1]
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(blob,validate=True))) as z:
        with zipfile.ZipFile(io.BytesIO(z.read('wf24/WF21_tree.zip'))) as w:
            for key in ('physical','paired_r3','reduced','output','supervisor','operator_main','parent','same_pass'):
                put(key,w.read('wf16/'+key+'.py'),
                    r'cache|slot|outs|draw|scen|purpose|^def |\.code|commit|history|ordinal|REDUCED|\.rows|prelog|winner|eligible|candidate|\.files|^ *return ')
