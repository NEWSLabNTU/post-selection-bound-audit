"""PC contract for the original custodian. No default run path.
The external custodian checks the signed dispatch, its withdrawal state, slot and full pins.
Only that custodian can supply an authorized dispatch to the deployed callback.
"""
import hashlib
import json
import re
import sys

TAG='DENSE241_ACK28_01'
SCOPE='DenseTNT-CL1330-T1-a01'
ORDER='31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd'
def sha(b):
    return hashlib.sha256(b).hexdigest()

def ok(b):
    if not b:
        raise ValueError('STOP')

def after_release(port,checker):
    # port is the original custodian, never the body provider or a response.
    request,wrapper,host=port.paths()
    raw=port.request()
    h=sha(raw)
    ok(h==port.approved_request and port.wrapper_pin==sha(port.wrapper()))
    ok(type(host) is str and host.endswith('.241'))
    ok(len(raw)<=16384 and raw.startswith(b'nvidia-smi --help >/dev/null || exit 68\n'))
    ok(re.fullmatch('[a-f0-9]{64}',port.release_pin) and int(port.release_pin,16))
    ok(port.handoff(TAG,SCOPE,ORDER,h)==port.release_pin)
    # A durable, new, exclusive marker is mandatory before touching SSH.
    port.claim(TAG,port.release_pin,h)
    argv=[sys.executable,'-B',wrapper,host,'--script',request,'--timeout','160']
    p=port.original(argv)
    port.retain(p)
    ok(type(p.returncode) is int and p.returncode==0)
    rows=re.findall(rb'\[ssh_log\] #([1-9][0-9]*) host='+re.escape(host.encode('ascii'))+rb' rc=(?:0|70)\r?\n',p.stdout)
    ok(len(rows)==1)
    n=int(rows[0])
    m,out,err=port.only_this_receipt(n,host)
    result=checker.receipt(p.returncode,p.stdout,p.stderr,host,n,h,m,out,err)
    port.retain_status(result)
    return result
