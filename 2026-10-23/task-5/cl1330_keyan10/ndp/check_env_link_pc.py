"""Offline source-link fixture. Uses no study results, private records or service."""
import copy
import json
from pathlib import Path
import runpy

N = Path(__file__).resolve().parent
m = runpy.run_path(str(N/'env_link_pc.py'))
source = (N.parent/'records/numeric_sources_ndp_r2.json').read_bytes()
fixed = (N.parent/'records/fixed_output_scope.json').read_bytes()
reader = (N/'s5_staged/code/code.json').read_bytes()
data = m['fields'](source)
sha = m['digest']
record = dict(host='241', versions='fixture', precision='fixture', layout='fixture',
              record_sha256=sha(b'fixture only'), record_lines='fixture 1')
test = m['prepare'](source,reader,record)
links = dict(fixed_decision_sha256=sha(b'no decision'), inventory_review_sha256=sha(b'no review'),
             numeric_inventory_sha256=sha(test))
history = json.loads(fixed)['history']
cfg = dict(model='NDPNet', scope='T1', review_only=True, code=json.loads(reader),
           fixed_output=sha(fixed), ledgers={r['seed']:r['ledger'] for r in history}, **links)
env = {s:dict(r['fixed'], host=r['producer']['producer'], gpu=r['producer']['gpu'],
              layout=r['layout']) for s,r in data['per_seed'].items()}
evidence = dict(reader=cfg['code'], fixed_output_bytes=fixed, fixed_output=sha(fixed),
                environment=env, fixed_review=dict(source_scope=sha(fixed), noise=False,
                same_seed_ledger_window_only=True, cross_environment_pair=False, **links))
checked = dict(reader_manifest_bytes=reader, reader_record=record, source_map_bytes=source,
               source_map_sha256=sha(source), environment=copy.deepcopy(env), **links)


def probe():
    return m['compare'](cfg,evidence,test,checked)


if not __debug__:
    raise RuntimeError('checks disabled')
assert probe()==sha(test) and cfg['review_only']
bad = [
    (cfg,'numeric_inventory_sha256',sha(source)), (cfg,'scope','E9'),
    (checked,'reader_manifest_bytes',reader+b' '), (checked,'source_map_bytes',source+b' '),
    (checked,'inventory_review_sha256',sha(b'other')),
    (checked,'reader_record',dict(record,host='118')),
    (evidence['fixed_review'],'noise',True), (evidence['fixed_review'],'cross_environment_pair',True),
    (evidence,'fixed_output_bytes',fixed+b' '), (cfg['ledgers'],'20261006',cfg['ledgers']['20261007']),
    (env['20261006'],'adapter_sha256',env['20261008']['adapter_sha256']),
]
for d,k,value in bad:
    old = d[k]
    d[k]=value
    try:
        probe()
    except ValueError:
        pass
    else:
        raise AssertionError(k)
    finally:
        d[k]=old
for k,v in [('build','replay'),('precision','highest'),('producer_record_verified',True),
            ('paired_environment_resolved',True),('host','118')]:
    old = env['20261007'][k]
    checked['environment']['20261007'][k]=env['20261007'][k]=v
    try:
        probe()
    except ValueError:
        pass
    else:
        raise AssertionError(k)
    finally:
        checked['environment']['20261007'][k]=env['20261007'][k]=old
assert probe()==sha(test)
print('PC only. Source link matched. Rejected',len(bad)+5,'changes. No acceptance or release.')
