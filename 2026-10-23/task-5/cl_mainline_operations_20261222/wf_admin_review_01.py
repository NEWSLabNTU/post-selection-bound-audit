"""Offline check of explicitly identified administrative receipts only. No station or table access."""
import datetime as dt,hashlib,json,sys,re
from pathlib import Path
top=Path(__file__).resolve().parents[1]
prefix=top/'cl1330_keyan10/wf/approval22/preflight13'
logs=top/'cl131_post_seed2_tools/phase_b/ssh_log'
def H(x):return hashlib.sha256(x).hexdigest()
def packed(x):return json.dumps(x,sort_keys=True,ensure_ascii=True,separators=(',',':'),allow_nan=False).encode('ascii')
def decode(x):
    obj=json.loads(x)
    assert packed(obj)==x
    return obj
def pin(x):
    assert re.fullmatch('[0-9a-f]{64}',x)
    return x
def log(d,summary,script):
    n=summary['n']
    assert type(n) is int and n>10445
    g=logs/(str(n)+'_10.4.42.241')
    raw=(g/'meta.json').read_bytes()
    assert H(raw)==summary['meta']
    meta=json.loads(raw)
    assert meta['host']=='10.4.42.241' and meta['n']==n
    for field in ['start','end','rc']:assert summary[field]==meta[field]
    assert meta['rc']==0 and meta['start']<=meta['end']
    assert meta['stderr_sha256']==H(b'') and (g/'stderr.txt').read_bytes()==b''
    expected=(d/script).read_bytes()
    assert (g/'request.txt').read_bytes().replace(b'\r\n',b'\n')==expected
    assert H(expected)==meta['request_sha256']==summary['request']
    out=(g/'stdout.txt').read_bytes()
    assert H(out)==summary['stdout']==meta['stdout_sha256'] and out.endswith(b'\n')
    print('admin',n,meta['start'],meta['end'],H(raw),H(out))
    return decode(out[:-1])
def verify(kind,order,acceptsha):
    issue='WF7B241_'+kind.upper()+'_A01'
    d=prefix/(kind+'01')/('issue_'+issue)
    acc=(d/'accepted.json').read_bytes()
    assert H(acc)==pin(acceptsha)
    result=decode(acc)
    assert result['order']==order and result['truth_join'] is False
    assert result['compare_permit' if kind=='build' else 'project_permit'] is False
    raw=(d/'order.json').read_bytes()
    assert H(raw)==pin(order)
    g=decode(raw)
    assert g['phase']==kind and g['issue']==issue
    assert H((d/'permit.json').read_bytes())==g['permit'] and H((d/'budget.json').read_bytes())==g['s05_sha256']
    if kind=='build':
        assert result['begin']['n']==10448 and result['begin']['stdout']=='55abf5c9cb1c2813cd92fb9b71f13c6ec9b9461de310d4bbe0907f88347d2ad0'
    b,r,e=[log(d,result[k],s+'.sh') for k,s in [('begin','start'),('ready','status'),('terminal','collect')]]
    assert result['begin']['n']<result['ready']['n']<result['terminal']['n']
    assert [b['status'],r['status'],e['status']]==['STARTED','READY','COMPLETE']
    assert all(b[k]==r[k]==e[k] for k in ('issue','order','began','access','spent'))
    assert b['issue']==issue and b['order']==b['began']['order']==order and b['placement']==r['placement']==b['began']['placement']
    assert g['not_before_ns']<=b['began']['began_ns']<g['expires_ns']
    assert e['ended_ns']>=b['began']['began_ns'] and e['wait_rc']==0 and e['samples']>=2
    assert e==result['receipt'] and e['receipt_sha256']==r['receipt_sha256']==H(packed({k:v for k,v in e.items() if k!='receipt_sha256'}))
    for k in ('exit_sha256','done','pending','summary_sha256','trace_sha256','access','spent'):pin(e[k])
    assert (d/'ready.json').read_bytes()==packed(dict(begin=result['begin'],ready=result['ready']))
    assert (d/'accept.reserved').read_bytes()==packed(dict(order=order,receipt=e['receipt_sha256'],n=result['terminal']['n']))
    check=e['checked']
    if kind=='build':
        assert check['types'] is check['visualization'] is True
        pin(check['gate_sha256'])
    else:
        assert check['pass'] is True and check['windows']==4817 and check['bits_checked']==4817*30
        pin(check['comparison_sha256'])
        pin(check['coverage_sha256'])
    print('accepted',kind,acceptsha,'order',order)
    print('start_ns',b['began']['began_ns'],'end_ns',e['ended_ns'],'wait',e['wait_rc'],'samples',e['samples'])
    print('checked',check,'receipt',e['receipt_sha256'])
    print('aggregate counters',e.get('increase'),e.get('peak'))
    print('prior phase verified. No subsequent authority.')
if __name__=='__main__':verify(*sys.argv[1:])
