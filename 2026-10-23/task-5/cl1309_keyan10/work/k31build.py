from context9 import *
from difflib import unified_diff
import re
a=identify('XR08').read_text('utf8')
def patch(src,diff):
    lines=src.splitlines(True);i=0;out=[]
    for line in diff.splitlines(True)[2:]:
        if line.startswith('@@'):
            pos=int(re.match(r'@@ -(\d+)',line)[1])-1
            assert i<=pos
            out.extend(lines[i:pos]);i=pos
        else:
            assert line[0] in ' +-'
            if line[0]!='+':
                assert lines[i]==line[1:]
                i+=1
            if line[0]!='-':out.append(line[1:])
    return ''.join(out+lines[i:])
def connect(s):
    insert='    with ExitStack() as stack:\n        ordered,dbs=bind(cfg,stack)'
    if insert not in s:insert='    with ExitStack() as stack:\n        dense=runtime.dense_binding'
    assert s.count(insert)==1
    s=s.replace(insert,'''    # Resolve the existing authorized in-process table recipient before access.
    import paper1309
    receive=runtime.paper_summary
    need(callable(receive),"same-call paper recipient")
'''+insert)
    target='    private_decomp=j.pop("_private_decomp")'
    assert s.count(target)==1
    s=s.replace(target,target+'''
    # Original seed receipts, support, independent check and paired indices have closed.
    # Assemble before JSON emission. Never place the new columns in either JSON.
    paper=paper1309.build(j,private_decomp)''')
    target='    j["_private_decomp"]=private_decomp'
    return s.replace(target,'''    # Acknowledge the complete authorized internal table before joint success.
    need(receive(pin,paper) is True,"paper summary not consumed")
'''+target)
b=connect(a);c=patch(a,identify('XD13').read_text('utf8'))
d=connect(c)
for x in (b,d):compile(x,'<CL1309 local>', 'exec')
def delta(name,original,changed):
    return ''.join(unified_diff(original.splitlines(True),changed.splitlines(True),'a/'+name,'b/'+name))
out('k31/main_candidate_CL1309.py',b)
out('k31/PAPER.diff',delta('main_candidate_CL1308.py',a,b))
out('k31/DENSE_OPTION.diff',delta('main_candidate_CL1309.py',b,d))
assert patch(b,delta('main_candidate_CL1309.py',b,d))==d
import hashlib
out('k31/DENSE_MERGED.sha256',hashlib.sha256(d.encode()).hexdigest()+'  in-memory LF only. Pending B3-B5 approvals. No source switch.\n')
print('ok')
