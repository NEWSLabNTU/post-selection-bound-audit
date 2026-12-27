RUN='WF-O-CL1307-a01'
MH='b1579d569a96ab3f9cebd90c76db4246ea9ef9dedeb45386dca5bab41be1173b'
RULE='0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be'
RULE_CLAIMS='b23601382495c2b6cf6492740991358c6b87d994a5060a88ae320f52b124dc4e'
def verify_sequence(g,ok):
    q=g['sequence']
    ok(g['rule']==RULE and g['rule_claims']==RULE_CLAIMS)
    ok(q['run']==g['run']==RUN and q['gpu']==g['gpu'] and q['rule']==RULE)
    ok(q['site_receipt']==g['site_receipt'] and q['shared']==g['shared'])
    ok(q['priority']==g['priority']=='SHARED_O')
    ok(q['amendment']=='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8')
    ok(q['claims']=='60ef3d8e97a1d93d95f6a097e6976714b288f17bb2dab1859654fa62fe239660')
    ok(all(q[k] is True for k in ('sole_issuer','no_hp_delay','mtr_science_preserved','wf_o_ready')))
    ok(set(q['vram'])=={'wf_mib','growth_mib','reserve_mib'})
    ok(all(type(x) is int and x>0 for x in q['vram'].values()))
    ok(type(q['until_ns']) is int and q['until_ns']>q['from_ns']>0)
    ok(set(q['seconds'])=={'load','forward','io','readback','handover','gap'})
    ok(all(type(x) is int and x>0 for x in q['seconds'].values()))
    ok(sum(q['seconds'].values())<=2*q['seconds']['gap'])

