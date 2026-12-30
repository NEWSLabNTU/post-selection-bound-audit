"""Only the ordinary code for the first row, rank and draw, not a software import."""
from pathlib import Path
import io, base64, zipfile
d=Path(__file__).resolve().parent
b=(d.parents[1]/'cl1328_keyan10/wf/cpu28/inactive28.sh').read_bytes()
with (d/'records/layout.txt').open('x',encoding='utf8',newline='\n') as out, \
     zipfile.ZipFile(io.BytesIO(base64.b64decode(b.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True))) as z, \
     zipfile.ZipFile(io.BytesIO(z.read('wf24/WF21_tree.zip'))) as w:
    for f,start,end in (('paired_r3',13,72),('readers39/native',30,66),('parent',14,22),('same_pass',14,35)):
        for n,s in enumerate(w.read('wf16/'+f+'.py').decode('utf8').splitlines(),1):
            if start<=n<=end:
                print(f,n,s,file=out)
