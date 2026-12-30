"""Offline administrative checks. No SSH invocation, directory access or body output."""
import ast
from datetime import datetime
import hashlib
import json
import re

WRAPPER='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
SCRIPT='4fed8012d7a9539705d4df8e7f13b22a35b2506f299b9bd2954b06991ea86565'
MANIFEST='47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542'
HOST='10.4.42.241'


def require(ok,k):
    if not ok:
        raise ValueError(k)


def h(b):
    return hashlib.sha256(b).hexdigest()


def guard(wrapper,host,text):
    require(h(wrapper)==WRAPPER,'wrapper')
    nodes={a.targets[0].id:a.value for a in ast.parse(wrapper).body if isinstance(a,ast.Assign)}
    require(host in ast.literal_eval(nodes['HOSTS']),'route')
    # Same approved flags as the bare --script call. Require zero matches, including rm.
    for key in ('DENY','RM'):
        expr=nodes[key]
        require(ast.unparse(expr.func)=='re.compile' and len(expr.args)==1 and
                not expr.keywords,'guard schema')
        require(re.search(ast.literal_eval(expr.args[0]),text) is None,key)


def request(wrapper,command,absolute,script):
    require(command=='python -B cl131_post_seed2_tools/phase_b/ssh_log.py '+HOST+
            ' --script "'+absolute+'" --timeout 600','invocation')
    require(type(script) is bytes and len(script)==118575 and h(script)==SCRIPT,'request')
    text=script.decode('ascii')
    require('\r' not in text and text.endswith('\n'),'line mode')
    guard(wrapper,HOST,text)
    return SCRIPT


def parse(raw):
    def unique(items):
        out=dict(items)
        require(len(out)==len(items),'duplicate field')
        return out
    require(type(raw) is bytes,'wire type')
    out=json.loads(raw.decode('utf8'),object_pairs_hook=unique)
    require(type(out) is dict,'object')
    return out


def expected(root,code):
    for pair in (root,code):
        require(type(pair) is list and len(pair)==2 and all(type(i) is int for i in pair)
                and pair[0]==2065 and pair[1]>0 and pair[1]!=33751041,'tree identity')
    require(root!=code,'root alias')
    return dict(status='SOFTWARE_ONLY',host='newslab-server-241',uid=1000090,root=root,code=code,
                count=21,logical_bytes=170393,manifest=MANIFEST,packages=166,
                python='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8',
                version='f3d75376f3eb55cfaee80d548d3a992b0a3df2dc5361921de12a2aeccda127ab',
                catalog='e99446330f47c535aa8ac0d53f272c37d117d9d5e8b10150bac6cb1b343732f5')


def receipt(*,number,outer_rc,script,local_request,meta,stdout,stderr):
    """Caller supplies only this authenticated invocation. No index or log traversal."""
    require(type(number) is int and number>0 and type(outer_rc) is int and outer_rc==0,'outer')
    require(h(script)==SCRIPT,'original bytes')
    require(type(local_request) is bytes and local_request in
            (script,b'\r\n'.join(script.split(b'\n'))),'local log')
    m=parse(meta)
    require(set(m)=={'n','host','start','end','rc','request_sha256','stdout_sha256','stderr_sha256'}
            and type(m['n']) is int and m['n']==number and m['host']==HOST,'number')
    require(type(m['rc']) is int and m['rc']==0,'real exit')
    a,b=[datetime.fromisoformat(m[k]) for k in ('start','end')]
    require(a.utcoffset() is not None and b.utcoffset() is not None and a<=b,'time')
    require(type(stderr) is bytes and not stderr,'stderr')
    require(m['request_sha256']==SCRIPT and m['stdout_sha256']==h(stdout)
            and m['stderr_sha256']==h(stderr),'stream binding')
    frame=parse(stdout)
    canonical=expected(frame.get('root'),frame.get('code'))
    require((json.dumps(canonical,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')
            ==stdout,'software receipt')
    return dict(n=number,start=m['start'],end=m['end'],root=canonical['root'],code=canonical['code'],
                stdout_sha256=h(stdout),meta_sha256=h(meta),local_request_sha256=h(local_request))
