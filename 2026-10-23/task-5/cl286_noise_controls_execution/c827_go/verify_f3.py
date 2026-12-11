"""Read back two genuine generations and compare independent disk and call-site evidence."""
import hashlib
import json
from pathlib import Path


def verify(before, after):
    identity = ('run_id', 'freeze_sha256', 'bindings_sha256', 'mode')
    first = before['first']
    second = after['second']
    for record in (before['launch'], before['terminal'], first['identity'],
                   after['launch2'], after['terminal2'], second['identity']):
        assert all(record[k]==before['receipt'][k] for k in identity)
    assert before['launch']['request'] != after['launch2']['request']
    assert before['terminal']['generation']==1 and before['terminal']['status']=='ack_timeout'
    assert after['terminal2']['generation']==2 and after['terminal2']['status']=='completed'
    assert after['replay']['generation']==2 and after['replay']['role']=='A1'
    assert after['replay']['run_id']==before['launch']['run_id']
    assert first['generation']==1 and not first['existed_before']
    assert second['generation']==2 and second['existed_before']
    assert first['acknowledged']==second['acknowledged']
    envelope = before['receipt']
    assert envelope==after['receipt']
    digest=envelope['payload_sha256']
    assert all(row['received_sha256']==row['published_sha256']==digest for row in (first,second))
    for group in [before,after]:
        assert group['actual_sha256']==digest
        assert group['actual']==envelope['payload']
        assert group['actual']['child_exitcode']==1 and group['actual']['role']=='A1'
        assert group['actual']['status']=='completed'
        assert [s['role'] for s in group['spawn']].count('A1')==1
    return digest


def witness(d, plan, approval_path, info, rec, phase):
    argv=d.ssh_argv(plan)+[d.remote_command(plan,d.sha(approval_path),info['root']+'/cl827_witness.py',[phase])]
    raw=d.run_saved(argv,'f3_witness_'+phase,rec)
    return d.parsed(raw,'F3_WITNESS ')


def finish(d, CT, local, rec, log, initial_number, plan, approval, info, first, rc):
    assert rc==0
    task=local/'task'
    sessions=list((task/'truth_run_01/controller_sessions').iterdir())
    assert len(sessions)==1
    session=sessions[0]
    final=d.load(session/'remote_final_status.json')
    publication=d.load(session/'publication.json')
    assert publication['appended'] and (task/'REPORT_CL286.md').read_bytes().count(b'<!-- CL286 amendment04 report ')==1
    assert final['terminal']['status']=='completed' and len(final['receipts'])==15
    rows=[r['receipt'] for r in final['receipts']]
    assert all(r['payload']['status']=='completed' for r in rows)
    assert [r['ack']['acknowledgement']['number'] for r in final['receipts']]==list(range(initial_number+1,initial_number+16))
    assert CT.last_number(log.read_bytes())==initial_number+15
    text=CT.receipt_text(rows[0]['payload'])
    assert rows[0]['role']=='A1' and log.read_text(encoding='utf-8').count(text)==1
    after=witness(d,plan,approval,info,rec,'after')
    digest=verify(first,after)
    compared=d.parsed(d.run_saved(d.ssh_argv(plan)+[d.remote_command(plan,d.sha(approval),info['root']+'/p14_compare.py')],'compare',rec),'P14_COMPARISON ')
    assert compared['passed'] and compared['crosses']==6 and compared['roles']==15 and compared['real_HDF5_opens']==0
    extra=d.collect_case(plan,approval,info,rec)
    assert extra['status']=='completed' and extra['compared']==15
    d.save(rec/'NATIVE_RESULT.json',dict(passed=True,case='F3',original_case='F1',generations=[1,2],terminal=['ack_timeout','completed'],A1_persisted_replayed_sha256=digest,A1_spawns=1,log_entries=15,CL168=6,report=compared['report_sha256'],publication=publication,reference_results=extra['compared']))
