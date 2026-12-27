from provisionC import *
import base64
v=(C/'event26.json').read_bytes();e=json.loads(v);u=e['decision'];s=t(C/'launch.sh')
assert v==wire(e) and s==t(C/'launch.template').replace('@ORDER@',sha(v)).replace('@LAYOUT@',layout).replace('@EVENT@',base64.b64encode(v).decode())
assert e['anchor']['decision']==sha(wire(u)) and u['proofs']=={k:sha(base64.b64decode(z)) for k,z in e['originals'].items()}
assert u['proofs']['shared']==h(G) and u['proofs']['operator']==h(X/'wfC.txt')
assert u['proofs']['review']==h(X/'rvC.txt') and u['proofs']['independent']==h(X/'mtC.txt')
assert e['allocation']['anchor']==sha(wire(e['anchor'])) and u['until_ns']-u['from_ns']==36000*10**9
assert u['budget']['seconds']==14400 and u['budget']['other_ram']==0 and u['layout']==layout
print(h(C/'launch.sh'),sha(v),sha(wire(u)),len(u['proofs']),datetime.datetime.fromtimestamp(u['until_ns']/1e9))
