"""Exercise only the new operator transport checks with fabricated metadata and no real log."""
import sys,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import station as k
from desk import *
with tempfile.TemporaryDirectory() as tmp:
    k.LOGS=P(tmp)
    def mock(b):
        p=k.LOGS/'777_10.4.42.241'
        p.mkdir()
        put(p/'stdout.txt',b)
        put(p/'stderr.txt',b'')
        put(p/'request.txt',b'mock\r\n')
        put(p/'meta.json',enc(dict(n=777,host='10.4.42.241',request_sha256=H(b'mock\n'),rc=0,
              stderr_sha256=H(b''),stdout_sha256=H(b),
              stdin_sha256='d725ae9efa9b32d841237ed034376fbb4fce1d8dba26d232e39b2dba7846b167')))
        return k.origin('777',H(b))
    header=get(R/'INSTALL.json',k.INDEX)[:-1]
    files=json.loads(header)['final']
    rows=['SOURCE_RUNTIME 166 69 '+H(header)]+['READBACK %s %s %s'%(n,v,v) for n,v in sorted(files.items())]+['PLACED 69 '+H(header)+' NO_TICKET_NO_RUN']
    k.installation(*mock(('\n'.join(rows)+'\n').encode()))
    k.synthetic((''.join('SYNTH %d observed PENDING expected PENDING\nSYNTH_CHAIN %d admin=MATCHED first-before-fd61=YES duplicate-clear=FALSE\n'%(s,s) for s in SEEDS)+'SYNTHETIC_ONLY PASS\n').encode())
    for g,should in ((7449,True),(7448,False)):
        b=('WF241 ADMIT wf20261006_a01 %d %d 0 %d %d %d UNUSED\n'%(time.time_ns(),110*2**30,16*2**30,16*2**30,g)).encode()
        try:k.room(SEEDS[0],b)
        except ValueError:need(not should)
        else:need(should)
    print('Synthetic origin, placement, admission OK. 7449 admitted and 7448 deferred. No custody or site access.')
