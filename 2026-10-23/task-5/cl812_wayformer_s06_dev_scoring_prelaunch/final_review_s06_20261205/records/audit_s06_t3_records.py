from pathlib import Path
import hashlib, json, re, sys

ROOT = Path(r'D:\Codex\2026-10-23\task-5')
OUT = Path(__file__).parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name, value):
    with (OUT/name).open('x', encoding='utf-8', newline='\n') as f:
        f.write(value)
def rel(p): return str(p.relative_to(ROOT)).replace('\\','/')

mode=sys.argv[1]
if mode == 'scan':
    roots=['cl784_wayformer_ledger_walk','cl788_wayformer_ledger_stage_b',
           'cl787_wayformer_ledger_stage_a','cl471_wayformer_training/records/cl784_ledger_walk']
    paths=set()
    for r in roots:
        paths.update(p for p in (ROOT/r).rglob('*') if p.is_file())
    paths.update(p for p in (ROOT/'cl471_wayformer_training').iterdir() if p.is_file())
    terms=re.compile(r'\bT3\b|cl143|changed[-_ ]batch|改批|padding perturb|填充扰动',re.I)
    inv=[];hits=[];skipped=[]
    for p in sorted(paths):
        if p.suffix.lower() not in {'.md','.py','.sh','.txt','.json','.tsv'}:
            skipped.append(rel(p)+'\textension');continue
        if any(t.lower() in {'sealed','truth','labels','heldout'} for t in p.relative_to(ROOT).parts):
            skipped.append(rel(p)+'\tprotected-name');continue
        if p.stat().st_size > 8_000_000:
            skipped.append(rel(p)+'\tsize>8MB');continue
        data=p.read_bytes(); text=data.decode('utf-8-sig',errors='replace')
        inv.append(f'{rel(p)}\t{len(data)}\t{hashlib.sha256(data).hexdigest()}')
        for n,line in enumerate(text.splitlines(),1):
            if terms.search(line): hits.append(f'{rel(p)}:{n}: {line[:1600]}')
    save('SEARCH_INVENTORY.tsv','path\tbytes\tsha256\n'+'\n'.join(inv)+'\n')
    save('SEARCH_HITS.txt','\n'.join(hits)+'\n')
    save('SEARCH_EXCLUSIONS.tsv','\n'.join(skipped)+'\n')
    print('Expected scope: four named recursive roots plus CL471 top-level files; text/metadata only; no server calls')
    print(json.dumps({'roots':roots,'text_files_searched':len(inv),'matching_lines':len(hits),'excluded_files':len(skipped)}))
elif mode == 'inputs':
    base=ROOT/'cl788_wayformer_ledger_stage_b/records/s05_full_01'
    pre=json.loads((base/'INPUT_PREFLIGHT.json').read_text())
    win=json.loads((base/'WINDOW_COUNTS.json').read_text())
    speed=json.loads((base/'SPEED_WINDOWS.json').read_text())
    print('schema',type(pre).__name__,list(pre)[:30],type(win).__name__,type(speed).__name__)
    if isinstance(speed,dict): print('speed_keys',list(speed))
    if isinstance(win,dict): print('window_keys',list(win))
    print('preflight',json.dumps(pre,ensure_ascii=False)[:9000])
    print('first_count',json.dumps(win[0] if isinstance(win,list) else next(iter(win.values())),ensure_ascii=False)[:1200])
    print('first_speed',json.dumps(speed[0] if isinstance(speed,list) else next(iter(speed.values())),ensure_ascii=False)[:1200])
elif mode == 'session':
    p=Path(r'C:\Users\12254\.codex\sessions\2026\11\24\rollout-2026-11-24T17-57-42-01a20cfd-64f8-7351-a1cc-9f1b309817cd.jsonl')
    hits=[];calls=[]
    terms=re.compile(r'\bT3\b|cl143|changed[-_ ]batch|改批',re.I)
    for n,line in enumerate(p.open(encoding='utf-8'),1):
        obj=json.loads(line);v=obj.get('payload',{});t=v.get('type','')
        if t in {'function_call','custom_tool_call'}:
            calls.append({'row':n,'timestamp':obj.get('timestamp'),'name':v.get('name'),'arguments':v.get('arguments',v.get('input'))})
        if terms.search(line):
            hits.append({'row':n,'timestamp':obj.get('timestamp'),'type':obj.get('type'),'payload':v})
    save('OWN_CHAT_T3_HITS.jsonl','\n'.join(json.dumps(x,ensure_ascii=False) for x in hits)+'\n')
    save('OWN_CHAT_TOOL_CALLS.jsonl','\n'.join(json.dumps(x,ensure_ascii=False) for x in calls)+'\n')
    print('Expected scope: this chat only; original session is local historical evidence, not current server observation')
    print('observed',len(hits),'T3/changed-batch rows;',len(calls),'tool calls')
elif mode == 'hashes':
    rows=[]
    for name in sys.argv[2:]:
        p=ROOT/name
        rows.append(f'{rel(p)}\t{sha(p)}')
    print('\n'.join(rows))
else: raise ValueError(mode)
