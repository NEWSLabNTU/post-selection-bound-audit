"""Only public program bytes and invented in-memory administrative fixtures."""
import csv
import hashlib
import io
import json
from pathlib import Path
import sys
import types

here=Path(__file__).resolve().parent
base=here.parent
def sha(b):
    return hashlib.sha256(b).hexdigest()


def ck(tag,v,e):
    print(tag,'observed',v,'expected',e,flush=True)
    if v!=e:
        raise SystemExit(1)


def bad(key,f):
    try:
        f()
    except ValueError as err:
        reason=str(err)
    else:
        reason='accepted'
    ck(key,reason,rules[key]['refusal'])
    seen.append(key)


def dump(d):
    return (json.dumps(d,sort_keys=True,separators=(',',':'))+'\n').encode()


if __name__=='__main__':
    paths=[Path(__file__),here/'ordinary_a.py',here/'PLAN_A.tsv',base/'PORT_HOST_Q3.txt',
           Path('cl131_post_seed2_tools/phase_b/ssh_log.py'),base/'install_only_q2.sh']
    pins=sys.argv[1:]
    ck('pin count',len(pins),len(paths))
    items=[p.read_bytes() for p in paths]
    for p,b,t in zip(paths,items,pins):
        ck(p.name,sha(b),t)
    _,source,plan,port,wrapper,script=items
    rules={row['key']:row for row in csv.DictReader(io.StringIO(plan.decode()),delimiter='\t')}
    ck('cases',len(rules),12)
    ck('plan inputs',all([r['test'],r['module']]==pins[:2] for r in rules.values()),True)
    mod=types.ModuleType('ordinary_a')
    exec(compile(source,'ordinary_a.py','exec',dont_inherit=True),mod.__dict__)
    line=port.decode().splitlines()[3]
    path=str(paths[5])
    ck('exact call and lexical acceptance',mod.request(wrapper,line,path,script),pins[5])
    seen=[]
    bad('A1',lambda:mod.request(wrapper,line+' --other',path,script))
    bad('A2',lambda:mod.request(wrapper,line,path,b'!'+script[1:]))
    bad('A3',lambda:mod.guard(wrapper,mod.HOST,'sudo'))
    # No log file, no credential, no service, no real directory pair.
    frame=dict(status='SOFTWARE_ONLY',host='newslab-server-241',uid=1000090,
               root=[2065,817],code=[2065,818],count=21,logical_bytes=170393,packages=166,
               manifest='47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542',
               python='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8',
               version='f3d75376f3eb55cfaee80d548d3a992b0a3df2dc5361921de12a2aeccda127ab',
               catalog='e99446330f47c535aa8ac0d53f272c37d117d9d5e8b10150bac6cb1b343732f5')
    fixture=dump(frame)
    log=b'\r\n'.join(script.split(b'\n'))
    def confirm(*,data=fixture,extra=None,rc=0,err=b'',local=log):
        meta=dict(n=7,host=mod.HOST,start='2001-01-01T00:00:00+08:00',
                  end='2001-01-01T00:00:01+08:00',rc=rc,request_sha256=sha(script),
                  stdout_sha256=sha(data),stderr_sha256=sha(err))
        if extra:
            meta.update(extra)
        return mod.receipt(number=7,outer_rc=0,script=script,local_request=local,
                           meta=dump(meta),stdout=data,stderr=err)
    ck('local bytes LF vs CRLF same transmitted request',confirm()['stdout_sha256'],
       confirm(local=script)['stdout_sha256'])
    ck('wire bytes',sha(fixture),confirm()['stdout_sha256'])
    ck('received roots',(confirm()['root'],confirm()['code']),(frame['root'],frame['code']))
    bad('A4',lambda:confirm(local=log[:-1]))
    bad('A5',lambda:confirm(extra={'n':8}))
    bad('A6',lambda:confirm(rc='timeout'))
    bad('A7',lambda:confirm(rc=1))
    bad('A8',lambda:confirm(err=b'!'))
    bad('A9',lambda:confirm(extra={'stdout_sha256':sha(b'!')}))
    bad('A10',lambda:confirm(data=dump(dict(frame,code=frame['root']))))
    bad('A11',lambda:confirm(data=dump(dict(frame,manifest=sha(b'!')))))
    bad('A12',lambda:confirm(data=fixture+b'\n'))
    ck('all planned',sorted(seen),sorted(rules))
    for p,t in zip(paths,pins):
        ck('after '+p.name,sha(p.read_bytes()),t)
    print('PASS static wrapper and invented local frames. No field logs, remote call or install.')
