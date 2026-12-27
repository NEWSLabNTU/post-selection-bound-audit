from pathlib import Path
import hashlib,sys,re,collections,zipfile
from xml.etree import ElementTree as ET
print(sys.version,'only standard library, cached worksheet strings')
t=Path(__file__).resolve().parents[2]
q=t/'outputs/crossref143_20261226/Crossref_143_取文优先清单.xlsx'
h=hashlib.sha256(q.read_bytes()).hexdigest()
ref='87a0b82f87e105b224460a9df34d9c940cea1196c9de0e5cbc6ef0548e62e07c'
print('xlsx sha observed',h,'expected',ref)
if h!=ref:raise SystemExit(2)
def parse(r):
 d={}
 for c in r.findall('{*}c'):
  k=re.sub('[0-9]','',c.get('r'))
  d[k]=c.findtext('{*}v') or ''.join(v.text or '' for v in c.iter('{*}t'))
 return collections.defaultdict(str,d)
def sheet(z,i):return [parse(a) for a in ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i)).findall('./{*}sheetData/{*}row')]
with zipfile.ZipFile(q) as z:
 a=sheet(z,1)
 print('columns',dict(a[0]))
 a=a[1:]
 print('observed records, unique local IDs, distinct nonblank doi, DOI present, expected user scope 143 records',len(a),len({r['B'] for r in a}),len({r['L'].lower().strip() for r in a if r['L']}),sum(bool(r['L']) for r in a))
 for c in ['C','F','R']:print('values',c,collections.Counter(r[c] for r in a))
 print('cross',collections.Counter((r['C'],r['F']) for r in a))
 print('priority track and completed items')
 for i,r in enumerate(a,2):
  if i<=12 or '已取' in r['F'] or 'Ghoul' in r['M'] or r['C'] not in ('P2','P3'):
   print(i,*(r[k] for k in 'ABCMNDLFEJ'))
 print('the 34 additional titles')
 for i,r in enumerate(a,2):
  if r['C']=='P2':print(i,r['B'],r['D'])
 for i,d in enumerate(sheet(z,2),1):
  s=' '.join(x for x in d.values() if x).strip()
  if s:print('note',i,s[:420])
print('END OF OBSERVATIONS')