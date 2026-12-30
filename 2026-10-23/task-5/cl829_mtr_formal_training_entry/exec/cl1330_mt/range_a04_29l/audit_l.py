"""Codex 29L audit. Primary: captured expanded PowerShell calls and patch targets.
Supplement: this same rollout, tool names and executable text only, from this order.
No model reasoning, old tool outputs, arbitrary session enumeration or SSH logs.
"""
import ast
import collections
import json
import os
from pathlib import Path
import re
import sys
from intake_l import here, root, refs, eq, checked

known = {**refs, **{
15: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\intake_l.py","19077edda0142d1c55029e33b6582c867e55732dd49fd275de4fce81ff2f135e"],
16: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\HANDOFF_MTR_WOMD_A04_28D.md","de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9"],
17: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\mtr_projection_h.py","8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8"],
18: ["cl1329_keyan11\\range_a04_28d_distance\\history_d1.py","7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"],
19: ["cl1329_keyan11\\range_a04_28d_distance\\summary_d1.py","98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"],
20: ["cl1329_keyan11\\range_a04_28e\\counts_e.py","b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"],
21: ["cl1329_keyan11\\range_a04_28h\\route_h.py","88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"],
22: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\paper_l.py","e04064332795a24c06013f8c68f0da30f94e83c51133fc2db4c49f54ca633582"],
23: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\connect_l.py","314e50834aacff8767ba41727ed45f06446906271e0d9f9eaf3397b0e0a927ab"],
24: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\example_l.py","97d18c0930ff1a6ed109bddcc4777f2ff2c58bf067d53c9c86a9ee6b9fd35f9d"],
25: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\manual_l.py","09d3284c48177f1b2370b6a4913c6063984d8be4b53dc06db0f4b24719168127"],
26: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\records\\intake_l.txt","bb6d466aa2a6512daf4d5c8be97d6106a58fbd10ac2dc653295624906da95ec4"],
27: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\wiring_l.py","f58f6c80f0af0a12a694f2ef598359c4f317c833d9294e680ce391d305755527"],
28: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\check_l.py","b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2"],
29: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\PLAN_MT_29L.md","52c8cdd0dcb39392dbb445e9026122717a47f2e74a05832044596dabcc1b1aaf"],
30: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\CLAIMS_PLAN_MT_29L.txt","8d3086cc60590a185519d6905388689b668d49a17deca0ae736cbc49ba84e532"],
31: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\records\\gate_plan_l.txt","4248f32b0d110c4a4bd7b06d41c6a88e52bf17252e4770c881151cec0a259d37"],
32: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\records\\check_l.txt","5dee2776d93a0d465d6e9cc68f25bb65dac5b0c7185b7d34a4504a154568fc4e"],
33: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\records\\operations_l.json","567f66b197596df567e83826ae1eaea9eef8d3429c17051b2188ee904ad99bbd"],
}}
log = Path("C:\\Users\\12254\\.codex\\sessions\\2026\\12\\14\\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
me = sys.argv[1]
checked(Path(__file__),me)
eq('same live session',log.stem.endswith(os.environ.get('CODEX_THREAD_ID','NONE')),True)
journal = json.loads(checked(root/known[33][0],known[33][1]))
eq('captured events inclusive 0..32',len(journal),33)
print('SCOPE only this task. Primary source records/operations_l.json. Paths relative to T5.')
# Check command positions, not quoted Select-String text or prose.
risk = re.compile(r'(?:^|[;\n|{}&])\s*(remove-item|clear-content|move-item|copy-item|rm|rmdir|'
                  r'del|unlink|erase|mv|cp|rd|ren|stop-process|start-process|taskkill|kill|'
                  r'ssh|scp|sftp|rsync|curl|invoke-expression|iex|invoke-command|'
                  r'invoke-webrequest|start-job|set-content|out-file|git|sudo|cmd(?:\.exe)?)\b',re.I)
quotes = re.compile(r"""'[^'\n]*'|"[^"\n]*" """.strip())
direct = collections.defaultdict(list)
roles = collections.Counter()
hits = []
for i,event in enumerate(journal):
    if 'cmd' not in event:
        targets = event['add'] if 'add' in event else [event['draft_edit']]
        for f in targets:
            direct[str((here/f).relative_to(root))].append(str(i)+'W')
        print(i,'apply_patch',','.join(targets),'new' if 'add' in event else 'pre-plan draft hunk')
        roles['patch'] += 1
        continue
    cmd = event['cmd']
    eq(str(i)+' '+event['tag']+' PowerShell exit',event['exit'],0)
    code = quotes.sub("''",cmd).replace('2>&1','')
    found = risk.findall(code)
    if '>' in code:
        found.append('redirect')
    if found:
        hits.append((i,found))
    roles['command'] += 1
    if 'Tee-Object' in cmd:
        print('  saved under records',event['tag'])
    for k,(path,digest) in known.items():
        if "'"+path+"'" in cmd:
            kind = 'H' if cmd.startswith('Get-FileHash') else 'R'
            if cmd.startswith('python '):
                kind = 'X' if path.endswith('.py') else 'W'
            direct[path].append(str(i)+kind)
eq('shell destructive, external, unaccounted redirects',hits,[])
print('events',dict(roles))
print('only new task files and one pre-freeze source edit. PowerShell 2>&1 is a stream merge.')
# Look at the last slice of the current rollout only. No contents leave this scanner.
markers = ['已接 29L 第 3 项'.encode(), '主线统筹确令。负责人刚明确'.encode()]
with log.open('rb') as f:
    end = f.seek(0,2)
    offset = max(0,end-3*1024*1024)
    f.seek(offset)
    if offset:
        f.readline()
    start = f.tell()
    raw = f.read()
lines = raw.splitlines(keepends=True)
cut = None
for n,b in enumerate(lines):
    if any(m in b for m in markers) and (b'"type":"message"' in b or b'"type":"agent_message"' in b or b'"type":"user_message"' in b):
        cut = n
        break
names = collections.Counter()
roll_hits = []
skipped = 0
if cut is not None:
    boundary = start+sum(map(len,lines[:cut]))
    print('same-thread supplementary slice [byte_start, byte_stop)',boundary,end)
    for i,b in enumerate(lines[cut:]):
        if b'"response_item"' not in b:
            continue
        try:
            payload = json.loads(b).get('payload') or {}
        except (ValueError,UnicodeError):
            skipped+=1
            continue
        if payload.get('type') not in ('custom_tool_call','function_call'):
            continue
        name = payload.get('name','?')
        names[name] += 1
        arg = payload.get('input') or payload.get('arguments') or ''
        # These are wrapper inputs. Raw shell runs are checked above, in expanded form.
        if isinstance(arg,str):
            # JavaScript object shorthand {cmd,...} is not a cmd.exe invocation.
            for match in risk.finditer(arg):
                if match.group(1).lower()=='cmd' and arg[match.end():].lstrip().startswith((':',',','}')):
                    continue
                roll_hits.append((i, match.group(1)))
    print('supplemental tool counts',dict(names),'unparsed trailing lines',skipped)
    print('supplemental lexical matches (inspect against expanded commands if any)',roll_hits)
else:
    print('Uncovered: no current marker in active on-disk slice. Use direct captured events 0..32.')
print('Non-shell JS memory formatting, slicing results and helper definitions have no independent file access.')
# Annotate actual Python call sites, including permitted subprocess and version checks.
for k in (15,17,18,19,20,21,22,23,24,25,27,28):
    p,h = known[k]
    source = checked(root/p,h)
    tree = ast.parse(source.decode('utf-8-sig'),filename=p)
    important, bad = [], []
    for t in ast.walk(tree):
        if not isinstance(t,ast.Call):
            continue
        label = getattr(t.func,'attr',getattr(t.func,'id',''))
        if label in ('remove','unlink','rmdir','rmtree','rename','replace_file','system','kill',
                     'Popen','send','urlopen','write_bytes','write_text','touch','mkdir'):
            bad.append((t.lineno,label))
        if label in ('run','open','read_bytes','read_text','setprofile','import_module','write'):
            important.append((t.lineno,label))
    print('C%02d calls'%k,sorted(important))
    eq('C%02d destructive calls'%k,bad,[])

groups = {
'0':(1,2,3,4,6,7,11,26),
'1':(8,9,10,12,13,14,16,17,18,19,20,21,23,27),
'2':(24,25,28,29,30,31,32),
'3':(33,)
}
section = {k:g for g,keys in groups.items() for k in keys}
premises = here/'records'/'premises_l.tsv'
eq('new inventory',premises.exists(),False)
lines_out = ['分类\t若不同则不成立的交班节\t编号\t文件\t事件号和访问方式\t依据']
for k,(p,digest) in sorted(known.items()):
    kind = '前提' if k in section else '工具'
    acts = list(direct[p])
    if k<=14: acts.append('6R')
    if k<=28: acts.append('26H')
    if k in (15,16,17,18,19,20,21,23,24,25,27,28,29,30): acts.append('27R')
    if k in (15,17,18,19,20,21,23,24,25,27): acts.append('27X')
    if k==5: acts.append('26X')
    if k==15: acts.append('26X')
    if k==29: acts.append('26R')
    if k==30: acts.append('26W')
    if k==33: acts.append('cut W')
    actions = ','.join(acts+['audit H' if k in (15,17,18,19,20,21,22,23,24,25,27,28,33) else 'final gate H'])
    lines_out.append('\t'.join([kind,section.get(k,'—'),'C%02d'%k,p,actions,digest]))
for name in ('research-core','research-analysis'):
    lines_out.append('前提\t0\t07\t'+str(Path.home()/'.codex'/'skills'/name/'SKILL.md')+'\t6H,7R\tC04 C26')
for name in (r'cl836_reviewer_superseded_check\superseded_check.py',
             r'cl958_reviewer_tools_v6\r3\commit_gate.py',
             r'cl834_reviewer_dispatch_conflict_check\handover_digest.py'):
    lines_out.append('工具\t—\tv6\t'+name+'\t26X,交班门 X\tC05 自身调用')
lines_out.append('背景\t—\tCodex\t本人本次会话末段\t31 名称,审计 R\t仅作补充，实际命令见 C33')
for name,access in (('audit_l.py','WX'),('records/operations_l.json','WR'),('records/premises_l.tsv','W'),
                    ('records/audit_l.txt','W'),('HANDOFF_MT_29L.md','WR'),('CLAIMS_HANDOFF_MT_29L.txt','WR'),
                    ('records/gate_delivery_l.txt','W')):
    lines_out.append('工具\t—\t末段\t'+name+'\t'+access+'\t扫描及后续预列，实退由本次原输出与相邻回执另证')
with premises.open('x',encoding='utf-8',newline='') as f:
    f.write('\n'.join(lines_out)+'\n')
print('premises_l.tsv body rows',len(lines_out)-1,'H hash / R read / X execute or import / W create or draft edit')
print('Server none, no receipt line ranges. No missing named files asserted.')
print('Limit: no OS syscall trace. Standard library/runtime and v6 internal reads are not a directory survey.')
print('Manual supplement: snapshot creation, audit, handoff and local digest/gate only after event 32.')
checked(Path(__file__),me)
print('END LOCAL SESSION AUDIT')
