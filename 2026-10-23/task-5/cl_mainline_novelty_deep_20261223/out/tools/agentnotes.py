import json,sys
B='C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/872c300e-77fd-4ac5-8c01-f3f32c6c5c7e/subagents/workflows'
for w in ('wf_a492d50a-e69','wf_e9f85919-573'):
    for l in open(B+'/'+w+'/journal.jsonl',encoding='utf-8'):
        r=json.loads(l)
        v=r.get('result') or r.get('value') or {}
        if not isinstance(v,dict): continue
        print('##',w,[k for k in v][:14])
        for k in v:
            if any(x in k.lower() for x in('note','bound','slip','dev','tool')): print('  ',k,':',json.dumps(v[k],ensure_ascii=False)[:1500])
