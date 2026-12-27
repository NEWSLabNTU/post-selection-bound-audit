"""Unissued DenseTNT B evidence projection. Takes verified administrative rows only.
Caller must authenticate each source and bind completeness and original line numbers.
No I/O, no activation and no automatic signoff from matching strings."""
from collections import Counter
from math import isfinite
import re
def require(ok):
    if not ok:raise ValueError('incomplete process evidence')
def by_process(records,plan):
    fields=('host','card_uuid','model','checkpoint','build','driver','python','numpy','torch','cuda','cudnn','extensions',
            'input_dtype','matmul_precision','autocast','tf32_matmul','tf32_cudnn','deterministic','layout','bundle')
    projected=[]
    jobs=set()
    blocks=set()
    totals=Counter()
    for rec in records:
        name=rec['job']
        require(name in plan and name not in jobs)
        jobs.add(name)
        q=plan[name]
        require(q['domain'] in ('main','train') and rec['domain']==q['domain'])
        require(q['model']=='DenseTNT' and rec['seed']==q['seed'] and q['seed'] in (20261006,20261007,20261008))
        require(rec['exit']==0 and rec['readback_confirmed'] is True)
        require(rec['frames']==60 and rec['modes']==6 and rec['single_row_index']==0 and rec['batch_size']==1)
        require(rec['source_authenticated'] is True and rec['process_birth']==q['process_birth'])
        require(isinstance(rec['count'],int) and rec['count']==q['count'] and rec['count']>0)
        require(rec['index_range_hash']==q['index_range_hash'])
        for f in fields:
            require(rec[f] is not None and rec[f]==q[f] and str(rec[f]).strip().lower() not in ('','unknown','none','unproven','pending'))
            loc=rec['sources'][f]
            require(loc['producer']==rec['process_birth'] and loc['first']>0 and loc['last']>=loc['first'])
            require(loc['path'] and re.fullmatch('[0-9a-f]{64}',loc['sha256']))
            projected.append((name,f,rec[f],loc['path'],loc['first'],loc['last'],loc['sha256']))
        require((rec['seed'],rec['domain'],rec['index_range_hash']) not in blocks)
        blocks.add((rec['seed'],rec['domain'],rec['index_range_hash']))
        totals[rec['seed'],rec['domain']]+=rec['count']
    require(jobs==set(plan))
    for s in (20261006,20261007,20261008):
        rows=[r for r in plan.values() if r['seed']==s]
        require(totals[s,'main']==3299254 and totals[s,'train']==36854)
        # Versions, layout and precision shared. Physical card and program may differ by signed assignment.
        for f in set(fields)-{'card_uuid','bundle'}:require(len({r[f] for r in rows})==1)
    for f in set(fields)-{'card_uuid','bundle','checkpoint'}:require(len({r[f] for r in plan.values()})==1)
    require(len({r['checkpoint'] for r in plan.values()})==3)
    return projected  # also verify partition and every roster identity independently, before any review
