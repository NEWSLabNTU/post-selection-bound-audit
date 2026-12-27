from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
def check(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want: raise SystemExit(1)
def read(p,h):
    check('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    check(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(rel,h,hc):
    p=T/rel
    c=read(p.with_name('CLAIMS_'+p.stem+'.txt'),hc)
    check('last line',c[-1],'RESULT: PASS')
    check('signed body',c[1],'draft sha256 after fill: '+h)
    return read(p,h)
import re,json
order=pair(*["cl_mainline_coord_resume_20261226/takeover/DISPATCH_PREP_AND_GATE_20261226.md","c59594390dea5f1ad469189b7c208c3962187fcf9f6963acf5376fe68a45939f","bf53ddc34c5ecf4242adc157b5cad26ccfd36e47606e04957397586f795da6d5"])
refs={}
for row in order:
    x=row.split(' | ')
    if len(x)==4 and x[0] in ('C03','C04','C05','C06','C07'):
        key,kind,name,h=x
        check('kind '+key,kind,'sha')
        check('root '+key,name[:3],"T5"+chr(92))
        refs[key]=(T/name[3:],h)
check('number of assigned references',len(refs),5)
for key,ck in [('C04','C05'),('C06','C07')]:
    p,h=refs[key];rc,hc=refs[ck]
    check('paired name',rc.name,'CLAIMS_'+p.stem+('_2' if ck=='C05' else '')+'.txt')
    r=read(rc,hc)
    check('receipt tail',r[-1],'RESULT: PASS')
    check('signed body',r[1],'draft sha256 after fill: '+h)
    doc=read(p,h)
    for i,line in enumerate(doc,1):
        if line.startswith(chr(96)*3+'claims'):break
        if line:print(key,i,line)
p,h=refs['C03']
owner=read(p,h)
for i in (7,12): print('C03',i,owner[i-1])
for spec in [["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e","8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c"],["cl1329_keyan11/b2_1226/pc_handover_1226_01/ACCEPTANCE_PLAN_WOMD_R5_20261226.md","aafa7ec94126fe6ad1a51b7ee8d7db04ca481bb5032b3c4b143ea51c058a3436","796b490f7d4638a6137a7f87b4355bcadfa52befa778fc5d193ba46cfbfc2f97"],["cl1329_keyan11/b2_1226/pc_handover_1226_01/ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP01.md","1beedaa50bf252fb867d9684e05f31dcbfd88ff22e025abfc08b31c6ba28fad1","03e9452a79bb33a866f805d224cef2e50ef40bba2758888e9a1ae2d27bd5d4bd"],["cl1329_keyan11/b2_1226/pc_handover_1226_01/STEP1_WOMD_R5_20261226.md","ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f","783bea99242a19a63297bb0ef17e00c8b006c40123beafb26b8bb33c33a2619b"]]:pair(*spec)
for path,h in [["cl958_reviewer_tools_v6/r3/commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],["cl958_reviewer_tools_v6/r3/review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"]]:read(T/path,h)
print('Only text identity and paper instructions. No follow-up on any prior source links.')
log=Path.home()/'.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl'
marker=('本次正式派发仅按你岗'+'一节').encode()
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget)(?![\w.-])')
first=last=0;calls=[]
with log.open('rb') as f:
    for n,b in enumerate(f,1):
        last=n
        if marker in b and not first:first=n
        if not first or b'call"' not in b:continue
        try: item=json.loads(b)['payload']
        except (ValueError,KeyError): continue
        if not isinstance(item,dict) or item.get('type') not in ('custom_tool_call','function_call'):continue
        arg=str(item.get('input',item.get('arguments','')))
        calls.append((n,item.get('name'),sorted(set(m.group() for m in risk.finditer(arg))),sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|jsonl)\b',arg)))))
print('Codex own record',log,'range',first,last,'tools',len(calls))
for c in calls: print('operation',*c)
print('Lexical call-input scan incl. quoted patterns; expected no destructive actions. Stored variables, inner calls and later editing manually appended in paper.')
