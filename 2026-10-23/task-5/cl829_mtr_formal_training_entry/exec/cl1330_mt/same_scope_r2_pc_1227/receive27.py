"""PC-side comparison after an independently approved, private original-wrapper call.
Pure bytes only. No SSH, logging, receipt allocation or private-path access here."""
from datetime import datetime
from inventory27 import need,parse,wire,pin,sha
REQ='1414b4b7abf965135f898662f93c107cb64c22371485dd6d60a3727b2af20da7'
def receive(req,meta,stdout,stderr,*,true_rc,allocated,controls):
    need(sha(req)==REQ and type(true_rc) is int and true_rc==0 and stderr==b'','transport')
    m=parse(meta)
    need(set(m)=={'n','host','start','end','request_sha256','rc','stdout_sha256','stderr_sha256'}
         and type(allocated) is int and allocated>0 and m['n']==allocated and m['host']=='10.4.42.241'
         and m['request_sha256']==REQ and type(m['rc']) is int and m['rc']==true_rc
         and m['stdout_sha256']==sha(stdout) and m['stderr_sha256']==sha(stderr),'meta')
    a,b=map(datetime.fromisoformat,(m['start'],m['end']))
    need(a.tzinfo and b.tzinfo and a<=b,'clock')
    r=parse(stdout)
    fixed=dict(scope='joint/a01-summary-schema-only',registered_names_exact=True,
               direct_S_CG='not_identified_in_registered_fields',own='not_established',
               simultaneous='not_identified',held_preserved=True)
    bits={'H_full_means','H_ci_pairs','resampling_prefix_metadata','certificate_four_only'}
    need(stdout==wire(r)+b'\n' and set(r)==set(fixed)|bits|{'seals','controls'}
         and wire({k:r[k] for k in fixed})==wire(fixed) and all(type(r[k]) is bool for k in bits),'projection')
    need(type(r['seals']) is list and len(r['seals'])==4 and all(map(pin,r['seals'])),'seals')
    need(set(controls)=={'disclosures','order_control'} and all(map(pin,controls.values()))
         and r['controls']==controls,'controls')
    return r
