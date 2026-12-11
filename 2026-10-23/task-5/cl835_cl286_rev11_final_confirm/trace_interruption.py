"""Contrast archive-derived states using only in-memory copies. Not a process kill test."""
from verify_inputs import BASE, REC, read
import json,hashlib
def canon(x):
    return (json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False,indent=2)+'\n').encode()
def sha(b):
    return hashlib.sha256(b).hexdigest()
lines=read(BASE/'c827F3/records/f3_witness_before.stdout.txt').splitlines()
a=json.loads(next(s[len('F3_WITNESS '):] for s in lines if s.startswith('F3_WITNESS ')))
original={k:v for k,v in a['actual'].items() if k!='child_exitcode'}
for name,actual,envelope in [('before replace',original,None),('after replace',a['actual'],None),('after publish',a['actual'],a['receipt']['payload'])]:
    pub=actual if envelope is None else envelope
    print(name,'actual',sha(canon(actual)),'existing envelope',envelope is not None,'published or reconciled',sha(canon(pub)),'exit evidence',pub.get('child_exitcode'),'recorded status',pub['status'])
print('Same intact bytes at EOF and after successful delivery before replace:',sha(canon(original)))
print('Evidence type: conditional trace of retained bytes. Actual F3 interruption was at A2.')
