from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()

# Only the previous filename-index outputs in this same Q7 session.
import json
self_pin()
needed={31,37,67,273,278,610,611,612,613}
print('CONTEXT references Q7 pre-interruption only',sorted(needed))
source=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
print('source',source.name)
for n,raw in enumerate(source.open('rb'),1):
    if n>46691:break
    if not (46642<n<46648 or 46686<n<46692):continue
    row=json.loads(raw)
    p=row.get('payload',{})
    if row.get('type')!='response_item' or p.get('type') not in ('function_call_output','custom_tool_call_output'):continue
    if p.get('call_id') not in ('call_bce5537bf00b42e9ac81b970bd5c0042','call_55ee629006154e9ca18e4350aca9a128'):continue
    txt=p.get('output','')
    if isinstance(txt,list):
        label=txt[1]['text']
        for q in sorted(needed):
            for m in re.finditer(r'(?:^|\s)'+str(q)+r'\s+(\S+)',label):
                print('RAW CONTEXT LABEL',n,q,m[1])
        txt='\n'.join(block['text'] for block in txt)
    print('INDEX',n,'characters',len(txt))
    for q in sorted(needed):
        for m in re.finditer(r"""(?:^|[\[\s])["']?"""+str(q)+r"""["']?[\s,:]+(?:\[)?["']?(cl[a-zA-Z0-9_./\\\-]+\.(?:py|md|txt|sh|in|tsv|json))""",txt,re.M|re.I):
            print('BACKGROUND',n,q,m[1].replace('\\\\','\\'))
self_pin()
