from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
source=Path('C:/Users/12254/.codex/sessions/2026/11/24/rollout-2026-11-24T18-17-28-01a20be8-89b2-7193-bcf0-693a18d388ca_01a20d0f-7cae-7722-825b-57295984723b.jsonl')
rows=[];outputs=[];active=False;approval_call=None
with source.open('rb') as f:
    for lineno,raw in enumerate(f,1):
        e=json.loads(raw);p=e.get('payload',{});typ=p.get('type')
        if e.get('type')!='response_item':continue
        if typ in ('function_call','custom_tool_call'):
            args=p.get('arguments',p.get('input',''))
            if not active and '核对 S4 并执行权限核查' in args:active=True
            if not active:continue
            row=dict(line=lineno,time=e.get('timestamp'),name=p.get('name'),call_id=p.get('call_id'),arguments=args)
            rows.append(row)
            if 'require_escalated' in args and 'run_approved.py' in args:approval_call=row
        elif active and typ in ('function_call_output','custom_tool_call_output') and approval_call and p.get('call_id')==approval_call['call_id']:
            outputs.append(dict(line=lineno,payload=p))
result=dict(source=str(source),direct_calls=rows,call_count=len(rows),cutoff_line=lineno,limitations='Direct orchestrator calls only. Nested script operations are supported by saved invocation and operation logs, not a complete OS audit. Later report/gate calls are outside cutoff. No agents used in S4.')
with (D/'SCOPE.json').open('x',encoding='utf-8') as f:json.dump(result,f,indent=2,ensure_ascii=False)
permission=dict(request=approval_call,tool_returns=outputs,decision_basis='Exact require_escalated request returned successful command execution; no denial returned. No separate reviewer rationale was exposed.',entry=json.loads((D/'APPROVED_ENTRY.json').read_bytes()))
with (D/'PERMISSION.json').open('x',encoding='utf-8') as f:json.dump(permission,f,indent=2,ensure_ascii=False)
print(json.dumps(dict(calls=len(rows),approval_request_found=approval_call is not None,matching_returns=len(outputs))))
