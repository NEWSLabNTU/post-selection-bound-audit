from pathlib import Path
import json
src=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
with src.open('rb') as f:
    for n,raw in enumerate(f,1):
        if n>46691:break
        if not (46642<n<46648 or 46686<n<46692):continue
        row=json.loads(raw)
        p=row.get('payload',{})
        if row.get('type')!='response_item' or p.get('type') not in ('function_call_output','custom_tool_call_output'):continue
        if p.get('call_id') not in ('call_bce5537bf00b42e9ac81b970bd5c0042','call_55ee629006154e9ca18e4350aca9a128'):continue
        out=p.get('output','')
        print(n, type(out),len(out))
        for i,item in enumerate(out if isinstance(out,list) else [out]):
            print(i,type(item),list(item.keys()) if isinstance(item,dict) else '',repr(item)[:150])
