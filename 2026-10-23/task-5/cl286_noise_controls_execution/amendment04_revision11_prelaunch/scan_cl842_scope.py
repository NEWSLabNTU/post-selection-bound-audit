"""Snapshot explicit CL842 thread inputs from the dispatch authoring window. Never export transcript outputs or inherited chat."""
from pathlib import Path
from datetime import datetime,timezone
import re,json,hashlib,sys
S=Path.home()/'.codex/sessions'
START='2026-12-01T05:30:00.000Z'
LOGS={
'HQ':S/'2026/11/24/rollout-2026-11-24T18-17-28-01a20be8-89b2-7193-bcf0-693a18d388ca_01a20d0f-7cae-7722-825b-57295984723b.jsonl',
'unit':S/'2026/12/01/rollout-2026-12-01T01-21-32-01a22d79-e26d-7580-a997-f94e84408806.jsonl',
'matrix':S/'2026/12/01/rollout-2026-12-01T01-21-26-01a22d79-cc29-75a1-ba68-f33dba416cfc.jsonl',
'remote':S/'2026/12/01/rollout-2026-12-01T01-21-21-01a22d79-b7d3-7bc0-b1cf-bce7a7c7151a.jsonl'}
PATTERNS={'remove_or_replace':r'\b(?:rm|rmdir|del|erase|Remove-Item|Move-Item|unlink|rmtree|delete|replace)\b','process':r'\b(?:kill|killpg|pkill|killall|Stop-Process|TerminateProcess)\b','source_control':r'\bgit\s+(?:reset|clean|push|checkout|restore)\b','remote':r'\b(?:ssh|scp|sftp|ssh_argv)\b','enumeration':r'\b(?:rg|grep|find|rglob|glob|Get-ChildItem|gci|dir|listdir|walk)\b','write':r'\b(?:write_bytes|write_text|Set-Content|Out-File|copyfile|Copy-Item|New-Item|mkdir)\b','escalation':r'require_escalated'}
def dump(f,obj):
    f.write(json.dumps(obj,ensure_ascii=False)+'\n')
def main():
    out=Path(__file__).resolve().parent/sys.argv[1]
    if out.parent!=Path(__file__).resolve().parent or out.exists():raise ValueError('new immediate child required')
    out.mkdir()
    end=datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00','Z')
    first={}; counts={};recs={}
    with (out/'tool_inputs.jsonl').open('x',encoding='utf8') as calls,(out/'lexical_flags.jsonl').open('x',encoding='utf8') as flags:
        for role,p in LOGS.items():
            cnt=0;last=None
            with p.open('rb') as f:
                for line_no,raw in enumerate(f,1):
                    m=re.match(rb'\{"timestamp":"([^"]+)"',raw)
                    if not m or not START<=m[1].decode()<=end:continue
                    d=json.loads(raw)
                    if d.get('type')!='response_item':continue
                    obj=d.get('payload',{})
                    if obj.get('type') not in ('function_call','custom_tool_call','tool_search_call','web_search_call'):continue
                    call={k:obj[k] for k in ('type','call_id','namespace','name','arguments','input','action') if k in obj}
                    ref=dict(role=role,line=line_no,time=d['timestamp'],ordinal=d.get('ordinal'),tool=call.get('name'))
                    dump(calls,dict(ref,call=call));cnt+=1;last=d['timestamp'];first.setdefault(role,last)
                    chunks=call.get('input',call.get('arguments',''))
                    if not isinstance(chunks,str):chunks=json.dumps(chunks)
                    hits={k:sorted(set(x.group(0) for x in re.finditer(r,chunks,re.I))) for k,r in PATTERNS.items()}
                    dump(flags,dict(ref,matches={k:v for k,v in hits.items() if v}))
            counts[role]=cnt;recs[role]=last
    summary=dict(start_utc=START,through_utc=end,exact_sources={k:str(v) for k,v in LOGS.items()},counts=counts,first_call=first,last_call=recs,
        limitations=['Tool inputs only; keyword hits include comments, generated source, dry runs, and quoted terms. Hits are not proof of execution.','Computed paths, subprocess and kernel operations, nested tools rendered in outputs, and unsaved or delayed transcript events are not separately observed. Use recorded launcher and test stdout/receipts for executed operations.','Final scanner and receipt verification calls may append records after this snapshot. Rerun to a fresh snapshot name, or explicitly describe the tail. No older history or unrelated task outputs exported.'])
    for n in ['tool_inputs.jsonl','lexical_flags.jsonl']:summary[n+'_sha256']=hashlib.sha256((out/n).read_bytes()).hexdigest()
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf8')
    print(end,counts)
if __name__=='__main__':main()
