from base26 import *
folder=W/sys.argv[1]
b=W/'B2'
p=t(X/'provisionB.py').replace("W=W/'B2'","W=W/"+repr(folder.name)).replace("Y/'coordB2'","Y/'coordC'").replace("h(C/'registrar.py')","h(C/'registrarC2.py')").replace("WF26B.zip","WF26C.zip").replace("COLD26B.sh","COLD26C.sh")
for n in ['REVIEW.sha256','LAYOUT.json']:p=p.replace(h(b/n),h(folder/n))
p+="""
for n in [9744,9745,9747,9748]:authenticated(n)
assert h(log(9746))=='6da5056cba8e09f1d17b3d5f9b87ada48a5a7c0d2c9ccb9e794b82513ca169c3'
assert 'present":[]' in t(log(9747)) and '2979329' in t(log(9747))
"""
put(X/'provisionC.py',p)
q=t(X/'orderB.py').replace("provisionB","provisionC").replace('WF_COORD26B','WF_COORD26C').replace('other_ram=28*gi','other_ram=0').replace("K6 increment priced at higher of actual and 28 GiB in parent","K6 additionally charged at actual unspent increment on every check by registrar and bridge, not a second fixed sum").replace('9738,9739)','9738,9739,9748)').replace('9742,9743)','9742,9743,9744,9745,9746,9747)').replace('Shared O now within 4 h.', '4 h after O admission in the eligible interval. Wait on server before any claim.').replace('21600','36000').replace('rvB.txt','rvC.txt').replace('mtB.txt','mtC.txt').replace('wfB.txt','wfC.txt').replace("host26.txt","hostC.txt").replace('concurrency=h(log(9738))','concurrency=h(log(9748))').replace(h(Y/'coordB2/launch.template'),h(Y/'coordC/launch.template'))
put(X/'orderC.py',q)
