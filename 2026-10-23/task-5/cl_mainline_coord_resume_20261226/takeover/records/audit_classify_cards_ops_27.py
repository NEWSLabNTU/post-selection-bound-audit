# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2300":["cl_mainline_coord_resume_20261226\\takeover\\records\\own_cards_bytes_27.jsonl","c91363b10752d1d5702324b560cffd9bd50384a9be77c5295e5e00ba33889d6c"],"2301":["cl_mainline_coord_resume_20261226\\takeover\\scan_cards_bytes_27.py","983c54fea91260f41e252d2ccf5a84a497b26a0ad7afd8a4a11a2bc074724516"],"2302":["cl_mainline_coord_resume_20261226\\takeover\\records\\scan_cards_bytes_27.txt","50f196f175dd296798d918e652461073e9aab56a1f7570ff40d45ce8f36b5261"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)

import json,re
check('ops 425 lines',len(lines(2300)),425)
check('scanner done',lines(2302)[-1].endswith(pins['2301'][1]),True)
for j,t in enumerate(lines(2300),1):
  entry,kind,code,who=json.loads(t)
  body=str(who)
  cat='前提'
  if re.search(r'SKILL.md|TALLY.md|REVIEW_RELEASE|\.py\b.*--expect-sha|gate_all|commit_gate|review_rules|verify_cards|audit_|scan_|prep_roles',body,re.I):cat='工具'
  if j in (145,155) or 'HANDOVER_TO_CODEX' in body or 'ROUTE_CARD27_243_' in body or 'CARD27_ROUTE_NDP243_' in body:cat='背景'
  link='第0步与原权限'
  for pat,title in [('owner_vram|VRAM|vrule','一 排期'),('owner_reply27|dense|CL1315','一 Dense 与二'),('wf241|241_wf|12751|p7_|card27_241','一 Wayformer 与二'),('243|12752','一 243 与二'),('118','一 118'),('139','一 139'),('142|6185','一 142'),('BYTE27|WOMD_FIRST_ID|NDP','二 历史与现核'),('permission27','回报授权')]:
    if re.search(pat,body,re.I):link=title;break
  if cat=='工具':link='方法与原件核对 '+link
  print(j,cat,link,entry,'source=own_cards_bytes_27.jsonl:'+str(j),sep='\\t')
check('six noncommands', [j for j in (5,11,39,40,49,88) if re.search('select-string|-match',json.loads(lines(2300)[j-1])[-1],re.I)],[5,11,39,40,49,88])
check('only nonzero command',[i for i,t in enumerate(lines(2300),1) if json.loads(t)[1]=='commandExecution' and json.loads(t)[2]!=0],[230])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
