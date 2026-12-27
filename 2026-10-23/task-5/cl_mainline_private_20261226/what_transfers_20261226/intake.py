import sys,platform,hashlib,importlib.util
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import re
print(sys.version)
t=Path(__file__).resolve().parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def test(t,x,y):
 print(t,'observed',x,'expected',y)
 if x!=y:raise SystemExit(2)
for path,expected in [["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_WHAT_TRANSFERS_20261226.md","14fe109651d7c73fcc6727114ce6a77498c01b37232e4e09a5ed0dfd96bb2013"],["cl_mainline_private_20261226/transfer_review_20261226/BOARD_TRANSFER_AND_MENU_20261226_r2.md","181e81f78bf81728d13077d13a2a479a17a955b83070afc00802e05d11a04780"]]:
 p=t/path
 matches=[]
 for c in sorted(p.parent.glob('CLAIMS_'+p.stem+'*.txt')):
  rec=c.read_text('utf-8-sig').splitlines()
  print(c.name,rec[1],rec[-1])
  if expected in rec[1]:matches.append(c)
 test('unique by sha',len(matches),1)
 c=matches[0]
 test('MATCHED '+c.name,c.read_text('utf-8-sig').splitlines()[-1],'RESULT: PASS')
 print('receipt',sha(c))
 test(path,sha(p),expected)
x=t/'outputs/crossref143_20261226/Crossref_143_取文优先清单.xlsx'
print('xlsx',x.name,sha(x))
with ZipFile(x) as z:
 wrt=ET.fromstring(z.read('xl/workbook.xml'))
 for i,ws in enumerate(wrt.findall('.//{*}sheet'),1):
  print('sheet',i,ws.get('name'))
  d=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i))
  rows=d.findall('./{*}sheetData/{*}row')
  print('rows',len(rows))
  for r in rows[:3]:print('||'.join(''.join(c.itertext())[:70] for c in r.findall('{*}c'))[:460])
print('openpyxl available',importlib.util.find_spec('openpyxl') is not None)
for skill in ['research-core','research-analysis']:print(skill,sha(Path.home()/'.codex'/'skills'/skill/'SKILL.md'))
print('RESULT: PASS')