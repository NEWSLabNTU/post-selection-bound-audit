"""PC only, no command execution, no site or protected objects. Compare historical administrative provenance."""
from pathlib import Path
import hashlib,re
Q=Path(__file__).resolve().parents[1]
P=Q.parent/'cl1005_multi_object_autobot_dev/heldout_port'
E=P/'records'
V=P/'code/v2'
R=P/'code/reh'
L=P/'code/launch_gen2'
def read(p):return p.read_text(encoding='utf8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def report(k,v,e):
    print(k,'observed=',v,'expected=',e,'match=',v==e)
    assert v==e
def rows(p,pat):
    return [(i,s) for i,s in enumerate(read(p).splitlines(),1) if re.search(pat,s)]
prior={n.lstrip('*'):h for h,n in (row.split(maxsplit=1) for row in read(E/'B_CODE_DIGESTS.txt').splitlines() if re.match('^[0-9a-f]{64} ',row))}
for n in ('v2/ho_pool.py','v2/ho_child.py','v2/ho_sandbox.sh','v2/make_config.py','reh/make_reh.py','reh/make_standin.py'):
    report(n,sha(P/'code'/n),prior[n])
for n in ('ho_child.py','ho_pool.py','ho_sandbox.sh'):
    report('ac2 '+n,sha(Q/'ac2'/n),sha(V/n))
p5=read(E/'P5.txt')
report('caller',sha(L/'call_a2.sh'),re.search('([a-f0-9]{64}) .*/call_a2.sh',p5)[1])
report('common',sha(L/'ho_start_common.sh'),re.search('== ([a-f0-9]{64}) ',read(L/'call_a2.sh'))[1])
report('configuration',re.search('--config-sha ([0-9a-f]{64})',p5)[1],re.search('CONFIG a2 ([0-9a-f]{64})',read(E/'P5A.txt'))[1])
report('batch',int(re.search("'batch_size': ([0-9]+)",read(V/'make_config.py'))[1]),128)
for p,pat in ((R/'make_reh.py',"'a':"),(V/'ho_pool.py','self.p = subprocess.Popen|child_started'),
              (V/'ho_sandbox.sh','unshare-all|exec bwrap'),(V/'ho_common.py','for dev, launch'),
              (Q/'ac2/ho_common.py','for dev, launch'),(L/'ho_start_common.sh','SAMPLE_SECONDS=|wmo_room;|^      wmo_card|ram_available_kb|--query-compute-apps'),
              (P/'remote/c1.sh','DURING'),(E/'P5.txt','^gates passed|^evidence:|^label process:'),
              (E/'P5_WAIT1.txt','^-- |"event": "stage"|^rc='),
              (E/'C1.txt','^7010$')):
    for i,s in rows(p,pat):
        if p.name=='P5.txt' and 'label process' in s:s=s.split(' exe=')[0]
        print(p.name,i,s)
d=read(L/'ho_start_common.sh').split('wmo_watch()')[1].split('done ) >>')[0]
print('DURING: RAM sample?', 'wmo_room' in d,'RSS?',bool(re.search('VmRSS|VmHWM|RssAnon',d)))
print('a2 local full named samples',[(n,len(list(E.rglob(n)))) for n in ('BEFORE.txt','DURING.txt','AFTER.txt')])
print('No site action. Historical snapshot can neither isolate process peak nor bound concurrent incremental cost.')
