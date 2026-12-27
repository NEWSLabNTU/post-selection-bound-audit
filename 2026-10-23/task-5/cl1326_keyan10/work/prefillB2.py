from base26 import *
B=W/'B2'
C2=Y/'coordB2'
p=t(X/'provision26.py').replace('import zipfile,io',"""import zipfile,io
origW=W
W=W/'B2'
C=Y/'coordB2'""").replace(h(W/'LAYOUT.json'),h(B/'LAYOUT.json')).replace(h(W/'REVIEW.sha256'),h(B/'REVIEW.sha256')).replace("W/'contract26.py'","origW/'contract26.py'")
p=p.replace("COLD26.sh","COLD26B.sh").replace("WF26.zip","WF26B.zip")
p+= """
assert pins['registrar.py']==h(C/'registrar.py')
assert pins['FILES.json']==h(origW/'stage/FILES.json')
assert pins['bridge26.py']==h(W/'bridge26.py')
for n in (9740,9741,9743):authenticated(n)
assert 'DIAG26_CURRENT_ONLY' in t(log(9743))
assert json.loads(t(log(9742,'meta.json')))['rc']==3 and h(log(9742))=='2c94961f83c24f17007649497c4dd29f7562f8765671768dee8154548897659c'
"""
q=t(X/'order26.py').replace('from provision26','from provisionB').replace('WF_COORD26 11','WF_COORD26B 11').replace('rv26.txt','rvB.txt').replace('mtreview26.txt','mtB.txt').replace('wf26.txt','wfB.txt').replace(h(C/'launch.template'),h(C2/'launch.template')).replace("W/'entry.diff'","origW/'entry.diff'").replace('28 GiB uncharged balance for K6 bounded again in parent','K6 increment priced at higher of actual and 28 GiB in parent').replace('registration=h(log(9705)),','registration=h(log(9705)),unissued_before=[h(log(i)) for i in (9740,9741,9742,9743)],first_coordinator=h(Y/"coord/event26.json"),')
put(X/'provisionB.py',p)
put(X/'orderB.py',q)
