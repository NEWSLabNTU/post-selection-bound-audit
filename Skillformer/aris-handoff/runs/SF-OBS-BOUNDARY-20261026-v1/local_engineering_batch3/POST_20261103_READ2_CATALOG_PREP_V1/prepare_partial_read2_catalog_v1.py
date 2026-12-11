"""Local receipt-metadata snapshot only. Output is intentionally not executable.

No array, manifest content, exclusion, DB or network reader exists here.
Accepted rows are authenticated by immutable ledger terminal-record SHA.
"""
import argparse,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
CONTRACT='SF-OBS-BOUNDARY-20261026-v1'
def require(ok,msg):
    if not ok:raise ValueError(msg)
def sha(raw):return hashlib.sha256(raw).hexdigest()
def canon(x):return (json.dumps(x,sort_keys=True,ensure_ascii=True,separators=(',',':'))+'\n').encode()
def pin(entry,cap=16<<20):
    p=Path(entry['path']);require(p.is_absolute() and p.is_file() and not p.is_symlink() and p.suffix=='.json' and p.stat().st_size<=cap,'local metadata path/cap differs')
    raw=p.read_bytes();require(len(raw)<=cap and sha(raw)==entry['sha256'],'metadata SHA differs');return json.loads(raw)
def build(sources):
    require(sources['schema']=='skillformer_partial_read2_catalog_sources_v1','source schema differs')
    frozen=pin(sources['frozen_scope'])['parents']
    expected={(r['role'],r['parent_log']) for r in frozen}
    require(len(expected)==len(frozen) and all(r['role'] in {'D0','V0','A'} for r in frozen),'scope duplicated or contains B')
    receipts=[];parents=[];missing=[];a_states=[];summary={}
    for role in ('D0','V0','A'):
        ledger=pin(sources['ledgers'][role])
        require(ledger['role']==role and ledger['contract_id']==CONTRACT,'ledger identity differs')
        rows=ledger['entries'];require(len({r['parent_log'] for r in rows})==len(rows),'ledger duplicate parent')
        require({(role,r['parent_log']) for r in rows}=={k for k in expected if k[0]==role},'ledger frozen scope differs')
        accepted=0
        for row in sorted(rows,key=lambda r:r['parent_log']):
            parent=row['parent_log'];state=row['state']
            require(state in {'NOT_STARTED','RUNNING','ENGINEERING_ACCEPTED'},'unrecognized ledger state; do not infer acceptance')
            item=dict(role=role,parent_log=parent,path=None,sha256=None)
            if state=='ENGINEERING_ACCEPTED':
                terminal=row['attempt_history'][-1]['terminal_record']
                require(terminal['kind']=='parent_receipt','accepted terminal kind differs')
                entry={k:terminal[k] for k in ('path','sha256')};rec=pin(entry,4<<20)
                require(rec.get('schema')=='skillformer_parent_engineering_receipt_v2'
                    and rec.get('status')=='ENGINEERING_ACCEPTED' and rec.get('contract_id')==CONTRACT
                    and rec.get('role')==role and rec.get('parent_log')==parent
                    and rec.get('numeric_arrays_read_by_receipt') is False,'receipt identity/status differs')
                item.update(entry);accepted+=1
            else:missing.append(dict(role=role,parent_log=parent,ledger_state=state,status='UNFINISHED_NOT_EXECUTABLE'))
            if role=='A':a_states.append(dict(parent_log=parent,status='ENGINEERING_ACCEPTED' if state=='ENGINEERING_ACCEPTED' else 'NOT_YET_ACCEPTED'))
            if role!='A' or state=='ENGINEERING_ACCEPTED':
                parents.append(dict(role=role,parent_log=parent));receipts.append(item)
        summary[role]=dict(total=len(rows),accepted=accepted,unfinished=len(rows)-accepted)
    parents.sort(key=lambda r:(r['role'],r['parent_log']));receipts.sort(key=lambda r:(r['role'],r['parent_log']))
    catalog=dict(schema='skillformer_read2_receipt_catalog_v1',parents=parents,receipts=receipts,
        A_acceptance_snapshot=dict(schema='skillformer_read2_A_acceptance_snapshot_v1',parents=a_states,
            as_of_utc=sources['snapshot_at_utc'],source_description='Pinned local D0/V0/A ledger snapshots and their authenticated terminal parent receipts; no server access.'))
    status=dict(schema='skillformer_partial_read2_catalog_status_v1',status='UNFINISHED_NOT_EXECUTABLE',
        executable=False,summary=summary,missing=missing,source_pins=sources,
        reason='All D0 including historical first and all V0 acceptance plus independent action approvals are required; this snapshot is not an execution bundle.')
    return catalog,status
def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument('--sources',required=True);p.add_argument('--sources-sha256',required=True);p.add_argument('--out',required=True);a=p.parse_args(argv)
    try:
        sources=pin(dict(path=a.sources,sha256=a.sources_sha256));catalog,status=build(sources)
        out=Path(a.out);require(out.is_absolute(),'output must be absolute');out.mkdir(parents=True,exist_ok=False)
        raw=canon(catalog);status['catalog_sha256']=sha(raw)
        (out/'READ2_PARTIAL_CATALOG_NOT_EXECUTABLE_V1.json').write_bytes(raw)
        (out/'CATALOG_STATUS_V1.json').write_bytes(canon(status));print(json.dumps(status['summary'],sort_keys=True));return 0
    except (OSError,ValueError,KeyError,TypeError,IndexError) as exc:print(str(exc),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
