"""Read-only server collection, usable in memory BEFORE root creation and later."""
import json,shutil,time
from pathlib import Path
from budget_inventory import collect,read_database,digest,registration_from_bytes,policy_gaps
from shared_budget import evaluate,require,BudgetRejected
from frozen_bindings import sha

def run(project, root, inventory_raw, cfg, testcfg, budget, phase, source_binding, package_files=None):
    project,root=Path(project),Path(root)
    registration=registration_from_bytes(inventory_raw)
    inventory=json.loads(inventory_raw)
    entries=[dict(e) for e in inventory['entries']]
    if policy_gaps(entries,registration):raise BudgetRejected('registered inventory role/provenance mismatch')
    observed=[cfg['ledger_path']]+[str(p) for p in sorted((project/'isolation').glob('**/*.sqlite3'))]
    testdb=Path(testcfg['ledger_path'])
    if testdb.exists():
        d=read_database(testdb)
        actual=json.loads({r['key']:r['value'] for r in d['metadata']}['config_json'])
        expected={k:testcfg[k] for k in ('project_root','reserve_free_bytes','budgets','legacy_committed')}
        if actual!=expected:raise BudgetRejected('test ledger config identity mismatch')
        entries.append({'path':str(testdb),'kind':'AUTHORITY','schema_sha256':entries[0]['schema_sha256'],
          'metadata_sha256':digest(d['metadata']),'evidence':[{'bound_config':testcfg}],
          'reason':'Exact this-attempt ledger, all test obligations counted.'})
        if str(testdb) in registration['entries']:raise BudgetRejected('attempt ledger conflicts with registered identity')
        registration['entries'][str(testdb)]=digest(entries[-1])
    snapshot=root/'source_snapshot.sqlite3'
    if snapshot.exists():
        entries.append({'path':str(snapshot),'kind':'SNAPSHOT','evidence':[source_binding],
          'frozen_binding':{'main_sha256':source_binding['sha256'],'evidence':[source_binding]},
          'reason':'Exact source main-file copy; no new authority.'})
        if str(snapshot) in registration['entries']:raise BudgetRejected('attempt snapshot conflicts with registered identity')
        registration['entries'][str(snapshot)]=digest(entries[-1])
    sums=collect(entries,observed,registration=registration)
    # Metadata envelope includes package, source copy, logs, cache and ledger. Bytes
    # already allocated in this envelope are already deducted by df, not future twice.
    allowance=budget['metadata_runtime_code_logs_ledger_allowance_bytes']
    used=0
    if root.exists():
        for p in [root,*root.rglob('*')]:
            if any(p==root/n or root/n in p.parents for n in ('artifact','autobot_sample')):continue
            used+=p.lstat().st_blocks*512
    if used>allowance:raise BudgetRejected('metadata/runtime envelope exceeded')
    metadata=allowance-used
    imax,eres=budget['index_maximum_reserved_bytes'],budget['E_reservation_bytes']
    if imax!=134217728 or budget['test_persistent_cap_bytes']!=4294967296:
        raise BudgetRejected('frozen test caps changed')
    if phase not in ('predeploy','before_index','before_E'):raise BudgetRejected('unknown budget phase')
    future={'scenes':metadata+(0 if phase=='before_E' else imax),'autobot_h5':eres}
    nxt={'autobot_h5':eres} if phase=='before_E' else {'scenes':imax}
    total=imax+eres+allowance
    if total>budget['test_persistent_cap_bytes']:raise BudgetRejected('test persistent commitments exceed cap')
    sizing=None
    if package_files is not None:
        # Upper bound for known deployment writes, not extra authority. File-based
        # rounding plus margin and directory allowance remain inside metadata cap.
        packed=sum(((len(b)+4095)//4096)*4096+65536 for b in package_files.values())
        source=Path(source_binding['path'])
        if sha(source)!=source_binding['sha256']:raise BudgetRejected('source snapshot main SHA mismatch')
        source_size=source.stat().st_size
        source_cost=((source_size+4095)//4096)*4096+65536
        directories=len({str(Path(n).parent) for n in package_files})+8
        minimum=packed+source_cost+directories*4096
        if minimum>metadata:raise BudgetRejected('known deployment+source exceeds metadata envelope')
        sizing={'package_rounded_margin':packed,'source_rounded_margin':source_cost,'directory_allowance':directories*4096,
          'known_minimum':minimum,'envelope':metadata,'remaining_envelope':metadata-minimum}
    result=evaluate(sums,cfg,shutil.disk_usage(project).free,future,nxt)
    result.update(server_ns=time.time_ns(),phase=phase,metadata_already_allocated=used,
      metadata_remaining=metadata,total_commitment_cap=total,known_deployment=sizing)
    return require(result)
