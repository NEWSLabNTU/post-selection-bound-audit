"""Only previously delivered aggregate rows, using their displayed digits.
Run from the project root. No station contact, labels or intervention files."""
from pathlib import Path
from decimal import Decimal as Z
from datetime import datetime
import re, json, base64,hashlib,ast
P={"br11":"cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/MAINLINE_BOARD_6_20270101_r7_11.md","absup21":"cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/choice_pair_0101/AUTOBOT_WOMD_OUT_IN_SPLIT_SUPPLEMENT.md","ndsup21":"WITHHELD_INPUTS/record_040","cc421":"cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/review_2133/DELIVERY_CC_SUPP02_SUPP03_SUPP04_20270101_PRIVATE.md","cc521":"cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/review_2133/DELIVERY_CC_SUPP05_20270101_PRIVATE.md","abmet21":"WITHHELD_INPUTS/record_031","ab488":"WITHHELD_INPUTS/record_016","abreq25":"WITHHELD_INPUTS/record_051","ndreq21":"WITHHELD_INPUTS/record_052","out21":"cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/review_2133/out_in_split_r3.py"}
read=lambda k:Path(P[k]).read_text(encoding='utf-8-sig')
parts={k:read(k).splitlines() for k in P}
def num(k,row,i):
 s=parts[k][row-1].split('|')[i].strip().replace('−','-')
 return Z(s.split()[0])
v1=ast.literal_eval(next(l[8:] for l in parts['abreq25'] if l.startswith('split64=')))
v2=re.search("S=module\\('([^']+)'",read("ndreq21"))[1]
s=hashlib.sha256(Path(P['out21']).read_bytes()).hexdigest()
for v in (v1,v2):assert hashlib.sha256(base64.b64decode(v)).hexdigest()==s
print("Both shipped split modules match",s)
def check(name,k,rows,ix,total,precision):
 a=[num(k,r,ix) for r in rows]
 assert min(a[:3])>0 and a[-1]<0 and abs(sum(a)-total)<=Z(precision)
 print(name,'classes',*[str(v) for v in a], 'net',total, 'net minus neither',total-a[-1], 'sum first three',sum(a[:3]),'net minus twice neither',total-2*a[-1])
check('AB raw','absup21',[503,507,511,515],5,num('br11',454,2),'0.002')
check('ND raw','ndsup21',[69,77,85,93],5,num('ndsup21',101,5),'0.000002')
check('WF calibrated','cc421',[226,227,228,229],8,num('cc421',230,8),'0.002')
check('WF raw','cc421',[245,246,247,248],8,num('cc421',249,8),'0.002')
w=sum(num('cc521',r,5) for r in (31,41));assert abs(w-num('cc421',230,8))<=Z('.002')
print('WF composition plus within from displayed rows',w)
for k,ii,idraw in [('absup21',[(523,524,525),(526,527,528)],2),('ndsup21',[(114,116,118),(115,117,119)],3)]:
 for rows in ii:
  a,c,r=[num(k,z,5) for z in rows]
  assert max(abs(num('br11',row,idraw)-val) for val,row in ((r-a,455),(c-a,457)))<=Z('.002')
  print(k,rows,'R-A',r-a,'C-A',c-a)
print('AB launch acknowledgement to exit',datetime.fromisoformat(json.loads(read('ab488'))['exit_time_taipei'])-datetime.fromisoformat(json.loads(read('abmet21'))['end']))
