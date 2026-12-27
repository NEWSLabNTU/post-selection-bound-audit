from checkdoc24 import *
from hashlib import sha256
from difflib import unified_diff
s=d/'e9'
target=P/'dense/t1_prepared'
target.mkdir(exist_ok=False)
pins={}
diff=''
for name,pin in [('pair24.py','0c18fe774e4bd924950c922483e500a6487605d82670678c3705ba2e84deb52b'),('custody24.py','ce7eed10eb4faa1d7b5c9fc088f70dd49203d8669097cebc7608d67d3d3344bf')]:
 f=s/name
 assert h(f)==pin
 old=t(f)
 if name.startswith('pair'):
  a=old.replace('Original-domain E9','Future original-domain T1').replace("'E9'","'T1'").replace("g['owner']==g['ruling']==ac.OWNER24","g['owner']==g['ruling']!=ac.OWNER24").replace("g['request']==ac.REQUEST24","g['request']!=ac.REQUEST24")
  a=a.replace("    pinned(configuration)",'''    pinned(configuration)
    need(configuration==g['configuration'] and g['activation']==ACTIVE_T1)
    need(g['K6_groups']==107 and g['K6_decision']=='accepted' and g['private_scope']=='T1')
    need(g['accepted_K6']!=g['T1_private'] and g['prior']=='unspent')
    need(g['layout']==LAYOUT_T1 and len(set(g['pairs'].values()))==3 and set(g['pairs'])==set(KEYS))
    for k in ('owner','request','accepted_K6','T1_private','provider_code','registrar'):pinned(g[k])''')
  a=a.replace("'numeric','coverage_code'","'layout','provider_code'").replace("r['numeric']==g['numeric'] and r['oracle']==g['coverage_code']","r['layout']==g['layout'] and r['provider_code']==g['provider_code']").replace("ruling=ac.OWNER24","ruling=g['ruling']")
  a+="""
ACTIVE_T1='d8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb'
LAYOUT_T1='14ce4545b25aac7713fb4156a70e476b912d1f14fba5f7ddbc7ac7f4379ac8c8'
def configuration(approval,p,basis,close,main):
    # Authenticated original B4 and separately approved T1 facts before any grant.
    from pathlib import Path
    import json
    need(approval['ruling']!=ac.OWNER24 and approval['accepted_K6']!=approval['T1_private'])
    for key in ('ruling','accepted_K6','T1_private'):pinned(approval[key])
    need(ident(close)==ac.CLOSE and close['plan']==ident(p) and close['basis']==ident(basis)==p['basis'])
    need(basis['model']=='DenseTNT' and close['anchors']==p['anchors'] and close['intakes']==p['intakes'])
    raw=Path(main.__file__).with_name('train_refs.json').read_bytes()
    need(sha(raw)==REF and json.loads(raw)['family']==p['B1_closes'])
    return dict(basis,scope='T1',train_sha=REF,source=ACTIVE_T1,clearance=approval['ruling'],
                positive_control=approval['accepted_K6'],code=main.code(),ledgers=close['ledgers'])

def reconcile(transport,tx_pin,reader,reader_pin,approval,triple,obs):
    # Separate authenticated transport then reader grants. No self-referential hashes.
    need(ident(transport)==tx_pin and ident(reader)==reader_pin and tx_pin!=reader_pin)
    need(reader['transport']==tx_pin and reader['plans']==list(map(ident,triple)))
    need(reader['observed']==ident(obs) and reader['approval']==ident(approval))
    for k in ('owner','ruling','request','activation','attempt','configuration','scope','model','layout',
              'T1_private','accepted_K6','K6_groups','K6_decision','private_scope',
              'provider_code','registrar','expires_ns','B5'):
        need(transport[k]==reader[k])
    for k in ('ruling','accepted_K6','T1_private'):need(reader[k]==approval[k])
    need(reader['model']=='DenseTNT' and reader['scope']=='T1')
    need(triple[0]['authority']==triple[1]['authority']==tx_pin)
    need(triple[2]['ruling']==approval['ruling']==reader['owner']!=ac.OWNER24)
    return True
"""
 else:
  a=old.replace('One E9','One T1').replace("'owner_source_ruling':OWNER24","'owner_source_ruling':self.g['ruling']")
  a=a.replace('        self.fd,self.host',"""        need(g['scope']=='T1' and g['ruling']==g['owner']!=OWNER24)
        need(plans[2]['ruling']==g['ruling'] and plans[2]['activation']==g['activation'])
        need(plans[0]['authority']==plans[1]['authority']==ident(g))
        self.fd,self.host""")
 diff+=''.join(unified_diff(old.splitlines(True),a.splitlines(True),fromfile='e9/'+name,tofile='t1_prepared/'+name))
 with (target/name).open('x',encoding='utf8',newline='\n') as file:file.write(a)
 pins[name]=h(target/name)
(target/'scope.diff').write_bytes(diff.encode())
print(pins,h(target/'scope.diff'))
