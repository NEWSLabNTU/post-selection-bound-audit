from start_i import eq,ref,bind,root
from pathlib import Path
from hashlib import sha256
import sys,json
p=Path(__file__)
eq('self before',sha256(p.read_bytes()).hexdigest(),sys.argv[1])
rows=bind(root/ref[5][0],ref[5][1])
html='\n'.join(rows)
start='<script id="source" type="application/json">'
data=json.loads(html.split(start,1)[1].split('</script>',1)[0])
want='W21 W22 W23 W24 W25 A03 A05 A11 A16 A17 A18 A04'.split()
for tag in want:
    active=[r for r in data['rows'] if r[0]==tag]
    print(tag, json.dumps(active,ensure_ascii=False))
print('other appendix names',list(data))
for n,s in enumerate(rows,1):
    if n>29 and any(tag in s for tag in want):
        print(n,s[:350])
eq('self after',sha256(p.read_bytes()).hexdigest(),sys.argv[1])
