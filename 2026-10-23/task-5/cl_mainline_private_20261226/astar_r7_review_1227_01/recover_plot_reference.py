from pathlib import Path
import difflib,json,hashlib,re
root=Path(__file__).resolve().parent
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
items=[]
key='F836D7044A3EBF79E9A508451E2BC48AC5910162FC50515F798712744906ACA5'
print('source',source.name,'original plateau execution result only')
with source.open('rb') as m:
    for i,raw in enumerate(m,1):
        if key.encode() not in raw:continue
        p=json.loads(raw).get('payload',{})
        if p.get('type') not in ('function_call_output','custom_tool_call_output'):continue
        st=str(p.get('output',''))
        if 'max point closure' in st and 'exit 0' in st:
            print('line',i,'original tail',st[-295:])
            match=re.search(key+r'[^A-F0-9]{0,14}([A-F0-9]{64})',st)
            if match:
                items.append(match.group(1).lower())
print('original result digest from archived run',items)
if items:
    old=(root/'figure.py').read_text(encoding='utf8')
    new=old.replace("b=read('plateau','4e454ca390610756e6e71c7d5b28ee7822149cf43eaae5f8b7a7a84a00a76b0c')","b=read('plateau','"+items[0]+"')")
    print('diff of plotting code, binding to original returned identity')
    print('\n'.join(difflib.unified_diff(old.splitlines(),new.splitlines(),fromfile='figure.py',tofile='figure_r2.py',lineterm='')))
    if old!=new:
        with (root/'figure_r2.py').open('xb') as h:h.write(new.encode('utf8'))
        print('figure_r2.py',hashlib.sha256((root/'figure_r2.py').read_bytes()).hexdigest())