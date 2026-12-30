"""Offline-only rendering, shell-token review and synthetic I/O. No station calls."""
from pathlib import Path
from hashlib import sha256
import contextlib
import ast
import io
import json
import shlex
import traceback
import types

D=Path(__file__).resolve().parent
R=D/'records'
PINS={'make_request.py':'df4000c7381f6b83ba97b221429eaf6c76c6630230eb4cdd7fa8ec6ba8584f52',
      'put_software.py':'7d370ccabe4f1929f351608848cecc53a0c6d559b17b5f02d4498a756b0aa1f4'}
RAW='5c0b5059eebc3cde9448552bd5b493702048acfcf12f25f79123e98270f2aeaf'
TABLE='c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2'


def eq(name,a,b):
    print(name,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:
        raise AssertionError(name)


def h(data):
    return sha256(data).hexdigest()


def module(name):
    raw=(D/name).read_bytes()
    eq(name,h(raw),PINS[name])
    result=types.ModuleType('offline')
    result.__file__=str(D/name)
    exec(compile(raw,name,'exec'),vars(result))
    return result


def tokens(text):
    first="nvidia-smi --help >/dev/null 2>&1 || exit 70\nset -euo pipefail\numask 077\nulimit -c 0\n"
    prefix=first+"builtin printf '%s\\n' "
    if not text.startswith(prefix):
        raise ValueError('first operation')
    executable='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
    quoted,marker,suffix=text[len(prefix):].rpartition(' | '+executable+' -IBS -X utf8 -c ')
    if not marker:
        raise ValueError('launch')
    payload=quoted[1:-1].replace("'\"'\"'","'")
    if shlex.quote(payload)!=quoted:
        raise ValueError('nonliteral')
    script,length,pin=shlex.split(suffix)
    if (shlex.quote(script)+' '+length+' '+pin+'\n'!=suffix or
            h(script.encode('ascii'))!=PINS['put_software.py']):
        raise ValueError('site body')
    return (payload+'\n').encode('ascii'),int(length),pin


def rejected(fn):
    try:
        fn()
    except ValueError as e:
        return str(e)
    return 'MISSED'


def main():
    self_pin=h(Path(__file__).read_bytes())
    desk=module('make_request.py')
    site=module('put_software.py')
    request,pin=desk.render()
    eq('literal LF',b'\r' not in request and b'\0' not in request,True)
    text=request.decode('ascii')
    raw,n,packet_id=tokens(text)
    eq('wrong first command',rejected(lambda:tokens('x'+text)),'first operation')
    eq('wrong interpreter options',rejected(lambda:tokens(text.replace(' -IBS -X utf8 -c ',' -S -X utf8 -c '))),'launch')
    eq('packet length and digest',(len(raw),h(raw)),(n,pin))
    eq('pinned command payload',packet_id,pin)
    eq('truncation',rejected(lambda:site.unpack(raw[:-1],n,pin)),'HOLD')
    eq('trailing byte',rejected(lambda:site.unpack(raw+b'x',n,pin)),'HOLD')
    init,prior,plan,files=site.unpack(raw,n,pin)
    eq('first LF byte pin',h(prior),RAW)
    eq('original init',h(init),desk.INIT)
    eq('plan',h(plan),TABLE)
    rows=json.loads(plan)['entries']
    eq('same 56',len(files),56)
    for i,row in enumerate(rows):
        eq('member '+str(i),h(files[row['key']]),row['sha256'])
    data=json.loads(raw)
    def amended(field,content):
        msg=site.pack(dict(data,**{field:content}))
        return rejected(lambda:site.unpack(msg,len(msg),h(msg)))
    eq('prior CRLF',amended('observation',data['observation'].replace('\n','\r\n')),'HOLD')
    eq('wrong initializer',amended('init',data['init']+' '),'HOLD')
    eq('wrong root',amended('plan',data['plan'].replace('p09_host_29n_a01','old_root')),'HOLD')
    replaced=dict(data['files'])
    replaced[rows[-1]['key']]+=' '
    eq('member 56 changed',amended('files',replaced),'HOLD')
    wrapper=desk.exact(desk.WRAPPER,desk.SSH)
    eq('original text audit',desk.guard(request,wrapper),None)
    eq('command policy stand-in',rejected(lambda:desk.guard(b'systemctl',wrapper)),'original command policy')
    # Preserve only fictitious identities in this test. No call to install or observe.
    api=site.load_init(init)
    tmp=R/'synthetic'
    tmp.mkdir()
    root=tmp/site.NAME
    root.mkdir()
    admin=root/'admin'
    admin.mkdir()
    calls=[]
    def standin(plan_arg, buffers, *, observed, approved_sha256):
        if (observed!=prior or approved_sha256!=RAW or plan_arg!=plan or buffers!=files):
            raise AssertionError('handoff mismatch')
        calls.append('bound')
        places={'host':site.HOST,'roots':{'source':['FAKE',1,2]},
                'software':{'fake'+str(i):'F'+str(i) for i in range(56)}}
        layout=site.pack(places)
        proof=site.pack(dict(state='SOFTWARE_ONLY',plan_sha256=TABLE,
                  observation_sha256=RAW,layout_sha256=h(layout),roots=places['roots'],
                  root=api['_identity'](root,True),store=api['_identity'](admin,True),
                  entries=[dict(key=k,location=[v]) for k,v in places['software'].items()]))
        return layout,proof
    fake=dict(api,PARENT=str(tmp),install=standin)
    site.load_init=lambda data:fake if data==init else None
    def test_channel(value):
        out=io.BytesIO()
        rc=site.channel(io.BytesIO(value),out,n,pin)
        return rc,out.getvalue()
    hold=(1,b'{"state":"HOLD"}\n')
    eq('pre-write stop',test_channel(raw[:-2]),hold)
    eq('no wrong delivery',calls,[])
    response=(0,b'{"count":56,"packet_sha256":"'+pin.encode('ascii')+b'","state":"SOFTWARE_ONLY"}\n')
    eq('public only',test_channel(raw),response)
    eq('forward once',calls,['bound'])
    for leaf in ('software.layout.json','software.readback.json'):
        eq('private synthetic '+leaf,(admin/leaf).is_file(),True)
    def denied(*args):
        raise OSError('FAKE private details must remain local')
    fake['_readback']=denied
    fake['_write_new']=lambda path,buf: [str(path),99,9]
    eq('private check fault',test_channel(raw),hold)
    eq('self',h(Path(__file__).read_bytes()),self_pin)
    for name,p in PINS.items():
        eq('after '+name,h((D/name).read_bytes()),p)
    with desk.REQUEST.open('xb') as target:
        eq('exclusive output',target.write(request),len(request))
    eq('review copy',h(desk.REQUEST.read_bytes()),h(request))
    print('REVIEW LF',len(request),h(request),'PACKET',n,pin)
    print('PASS PC only. Synthetic installation callback. No shell execution or credentials.')


if __name__=='__main__':
    with (R/'check_packet.txt').open('x',encoding='utf-8') as log:
        with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                raise
