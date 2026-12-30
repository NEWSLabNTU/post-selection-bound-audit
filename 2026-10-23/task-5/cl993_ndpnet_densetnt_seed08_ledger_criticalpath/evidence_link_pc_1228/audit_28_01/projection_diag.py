from pathlib import Path
import sys,re
c=Path(sys.argv[1])
# Print-only observation. Exact original text stays with original custodian.
with (c/'records'/'projection_diag.raw').open('xb') as raw:
    for name,token in (('deploy28.txt','reader pin vs job '),('emit28.txt','emitted bytes '),('deploy28.txt','station image 2026100'),('join.txt','2026100'),('staticmap.txt','2026100'),('emit28.post','RENDER_ONLY ')):
        for line in (c/'records'/name).read_text(encoding='utf8').splitlines():
            if line.startswith(token):
                raw.write((line+'\n').encode())
                print(name,re.sub('[a-f0-9]{64}','[64 hex]',line))
for n in ('desk_projection.py',):
    for line in (Path(__file__).parent/n).read_text(encoding='utf8').splitlines():
        if 'pin vs job' in line: print(n,line)
for line in (c/'deploy28.py').read_text(encoding='utf8').splitlines():
    if 'pin vs job' in line:print('deploy28.py',line)
