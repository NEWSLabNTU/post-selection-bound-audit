def collect_case(plan,approval_path,info,rec):
    text=run_saved(ssh_argv(plan)+[remote_command(plan,sha(approval_path),info['root']+'/check_case.py')],'cl822_check',rec)
    result=parsed(text,'CL822_RESULT ')
    save(rec/'CL822_RESULT.json',result)
    return result

def check_failed_case(CT,args,task,rec,first,log,initial_number,plan,approval_path,info):
    final=load(task/'truth_run_01/remote_final_status.json')
    envelopes=final['receipts']
    assert first!=0 and len(envelopes)==1
    item=envelopes[0]['receipt'];payload=item['payload']
    assert item['role']=='A1' and payload['status']=='stopped' and payload['child_exitcode']==1
    assert CT.receipt_text(payload) in log.read_text(encoding='utf-8')
    assert CT.last_number(log.read_bytes())==initial_number+1
    assert not (task/'truth_run_01/publication.json').exists()
    try:
        CT.main(args+['--continue','truth_run_01'])
    except ValueError as exc:
        message=str(exc)
        assert 'remote launch failed:' in message
        assert any(marker in message for marker in ('incomplete logged role cannot continue','completed/failed run cannot continue','every attempted role must be completed and reconciled before continuation'))
    else:
        raise AssertionError('continuation returned without expected rejection')
    result=collect_case(plan,approval_path,info,rec)
    assert result['status']=='stopped' and result['spawns']==['A1']
    assert CT.last_number(log.read_bytes())==initial_number+1
    save(rec/'NATIVE_RESULT.json',dict(passed=True,case='F2',observed_controller_rc=first,expected='nonzero; stopped A1 acknowledged once; continuation refused and no second spawn',continuation_error=message,result=result))
