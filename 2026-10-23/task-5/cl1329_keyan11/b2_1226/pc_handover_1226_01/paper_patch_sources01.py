"""Check review papers, their receipt lines and this session's paper operations only."""
import re, json, hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[2]
pins=[["cl_mainline_coord_resume_20261226/takeover/COORDINATOR_UPDATE_20261226_r3.md","56164e499ec9390d85a9f1df90bef5f8181fd9b03bab355f40ca04bc9f8e9a27","59d65a7f699629ac7267fa28fdba0b4227d313269208898292337b688e4e7cd1"],["cl_mainline_coord_resume_20261226/takeover/PAPER_RECEIPTS_20261226.md","f143aa195d23c233e5d7608f20936a41eb5da0c21b3ca5824ae673b0fa663ed2","102a06d79c1fb6522674c4c0fd9c439e42c540314df6fb16aee0c0ffcb458af8"],["cl1329_keyan11/b2_1226/pc_handover_1226_01/ACCEPTANCE_PLAN_WOMD_R5_20261226.md","aafa7ec94126fe6ad1a51b7ee8d7db04ca481bb5032b3c4b143ea51c058a3436","796b490f7d4638a6137a7f87b4355bcadfa52befa778fc5d193ba46cfbfc2f97"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e","8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c"],["cl_mainline_coord_resume_20261226/takeover/BOARD_R5_REVIEW.txt","452b8304327ae842a084ce2a26ed28e7ae8dc84ccf65697ae2662dccae9ce146"],["cl958_reviewer_tools_v6/r3/commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],["cl958_reviewer_tools_v6/r3/review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"]]
def check(name,seen,want):
    print(name,'observed',seen,'expected',want,flush=True)
    if seen!=want:raise SystemExit(1)
def data(p,h):
    check('present '+p.name,p.is_file(),True)
    raw=p.read_bytes()
    check(str(p.relative_to(T)),hashlib.sha256(raw).hexdigest(),h)
    return raw.decode('utf-8-sig').splitlines()
texts=[]
for path,digest,*receipt in pins:
    p=T/path
    if receipt:
        r=data(p.with_name('CLAIMS_'+p.stem+'.txt'),receipt[0])
        check('receipt tail',r[-1],'RESULT: PASS')
        check('receipt draft',r[1],'draft sha256 after fill: '+digest)
    texts.append(data(p,digest))
print('Text anchors. Only named papers, no secondary sources.')
for j,lines in enumerate(texts[:5]):
    for i,line in enumerate(lines,1):
        if line.startswith(chr(96)*3+'claims'):break
        if (j==0 and i in (10,26,27) or j==1 and re.search(r'科研（11）|验收计划|性质|底表|第五版|补清',line) or
            j==2 and (i in (28,30,32,34,61) or 40<=i<=57) or
            j==3 and (i in (48,49,50,51,52,53,74,91,105,107,109,111)) or j==4):
            print('C%02d L%d'%(j+1,i),line)
log=Path.home()/'.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl'
marker=('已收前三份文稿，'+'第一步按证据与缺口目录收').encode()
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget)(?![\w.-])')
first=last=0;calls=[]
with log.open('rb') as f:
    for n,b in enumerate(f,1):
        last=n
        if marker in b and not first:first=n
        if not first or b'call"' not in b:continue
        try:item=json.loads(b)['payload']
        except (ValueError,KeyError):continue
        if not isinstance(item,dict) or item.get('type') not in ('custom_tool_call','function_call'):continue
        arg=str(item.get('input',item.get('arguments','')))
        calls.append((n,item.get('name'),sorted(set(m.group() for m in risk.finditer(arg))),sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|jsonl)\b',arg)))))
print('Codex own record',log,'range',first,last,'tools',len(calls))
for c in calls: print('operation',*c)
print('Lexical scan of call inputs. Expected no destructive actions; quoted patterns and source names are not executions. Later drafting, stored expressions and nested calls covered manually in supplement.')
