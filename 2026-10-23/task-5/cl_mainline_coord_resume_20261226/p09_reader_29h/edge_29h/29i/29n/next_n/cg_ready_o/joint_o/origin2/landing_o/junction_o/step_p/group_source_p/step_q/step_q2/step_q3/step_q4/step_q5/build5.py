"""One PC-only draft from the original SW01 evidence. Never contacts the host."""
import ast, base64, hashlib, json, re, zlib
from pathlib import Path

HERE=Path(__file__).resolve().parent
T5=HERE.parents[17]
PRIOR=HERE.parent/'issue_12863'
PINS={
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/issue_12863/remote_body.py": "8f1de47f679da16d8aaea2d1d7f9739d63ae7eaea86684747ecea9cf7d00c99c",
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/issue_12863/make_request.py": "3be6b462fa54c7887aa5a86815caee66b505d073d360fe98545ec8fe84e5ad00",
  "cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stdout.txt": "077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38",
  "cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/meta.json": "48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e",
  "cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stderr.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
}
sha=lambda b:hashlib.sha256(b).hexdigest()
CMD='4fed8012d7a9539705d4df8e7f13b22a35b2506f299b9bd2954b06991ea86565'
SW='/home/thsxw/wf_cg_dev_29o_a01/software'
DST='/home/thsxw/wf_cg_dev_29o_a01/oversight'
OUTPUT=HERE/'install_oversight_once.sh'

def require(ok):
    if not ok:
        raise ValueError('unbound submission')

def metadata(meta,out,err):
    return (meta['n']==12863 and meta['host']=='10.4.42.241' and meta['rc']==0
            and meta['request_sha256']==CMD and meta['stdout_sha256']==sha(out)
            and not err and meta['stderr_sha256']==sha(err))

def same_image(buf,pins):
    return {name:sha(d) for name,d in buf.items()}==pins

def shell_ok(script,head,body):
    return (script==head+body+b'\nCL812_SOFTWARE_ONLY\n' and b'\r' not in script
            and script.count(b'\nCL812_SOFTWARE_ONLY\n')==1)

def main(report):
    def check(name,got,want):
        print(name,'observed',got,'expected',want,file=report,flush=True)
        require(got==want)
    blobs={}
    for path,pin in PINS.items():
        raw=(T5/path).read_bytes()
        check(Path(path).name,sha(raw),pin)
        blobs[Path(path).name]=raw
    out=blobs['stdout.txt']
    err=blobs['stderr.txt']
    meta=json.loads(blobs['meta.json'])
    check('SW01 meta',metadata(meta,out,err),True)
    check('only rc changed',metadata(dict(meta,rc=1),out,err),False)
    src=PRIOR/'make_request.py'
    ns={'__file__':str(src),'__name__':'offline_inputs'}
    exec(compile(blobs[src.name],str(src),'exec'),ns)
    ns['original'](out)
    check('root pair',ns['APPROVED_CANDIDATE'],(SW,DST))
    data=ns['get_inputs']()
    pins={n:p for n,(_,p) in ns['FILES'].items()}
    payload=base64.b64encode(zlib.compress(json.dumps(data,sort_keys=True).encode('ascii'),9)).decode('ascii')
    head=('#!/bin/bash\nset -eu\nnvidia-smi --query-gpu=index --format=csv,noheader,nounits >/dev/null\n'
          +'exec '+ns['PY']+" -IBS -X utf8 - <<'CL812_SOFTWARE_ONLY'\n"
          +'PACK='+repr(payload)+'\nPINS='+repr(pins)
          +'\nRECEIPT='+repr(out)+'\nEXPECTED='+repr(sha(out))
          +'\nAPPROVED='+repr((SW,DST))+'\n').encode('ascii')
    body=blobs['remote_body.py']
    check('body',sha(body),ns['BODY_PIN'])
    script=head+body+b'\nCL812_SOFTWARE_ONLY\n'
    check('shell',shell_ok(script,head,body),True)
    check('only terminator changed',shell_ok(script[:-2]+b'X\n',head,body),False)
    tree=ast.parse(b'\n'.join(script.split(b'\n')[4:-2]))
    const={s.targets[0].id:ast.literal_eval(s.value) for s in tree.body if isinstance(s,ast.Assign)}
    check('original stdout',const['RECEIPT']==out and const['EXPECTED']==sha(out),True)
    check('locations',const['APPROVED'],(SW,DST))
    decoded=json.loads(zlib.decompress(base64.b64decode(const['PACK'],validate=True)))
    buf={n:base64.b64decode(x,validate=True) for n,x in decoded.items()}
    check('pinned image',const['PINS']==pins and same_image(buf,pins),True)
    check('only live changed',same_image({**buf,'live_q2.py':buf['live_q2.py']+b' '},pins),False)
    check('ingredients',len(buf),9)
    names=('MODULES_Q2.sha256','bounded_q.py','linux_q.py','live_q2.py','local29p.py')
    for n in names:
        check(n,sha(buf[n]),pins[n])
        print(n,'bytes',len(buf[n]),file=report)
    print('five new files logical bytes',sum(len(buf[n]) for n in names),file=report)
    inventory={n:h for n,k,h in json.loads(buf['MANIFEST_Q2.json'])['modules']}
    extra={n:h for h,n in (r.split() for r in buf[names[0]].decode().splitlines())}
    shared=sorted(n for n,h in extra.items() if inventory.get(n)==h)
    check('common',len(shared),16)
    check('independent',sorted(set(extra)-set(shared)),sorted(names[1:]))
    print('shared via readback only',shared,file=report)
    for n,content in [('builder',Path(__file__).read_bytes()),('fragment',body)]:
        calls=sorted({ast.unparse(c.func) for c in ast.walk(ast.parse(content)) if isinstance(c,ast.Call)})
        print(n,calls,file=report)
        check('destructive direct calls '+n,[c for c in calls if re.search(r'\b(unlink|rmtree|remove|rename|kill|truncate|chmod|chown|replace)\b',c)],[])
    for row in (HERE/'records/premises5.txt').read_text(encoding='utf8').splitlines():
        if row.startswith('>'):
            check(row,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',row,re.I),[])
    with OUTPUT.open('xb') as f:
        check('write',f.write(script),len(script))
    check('readback',sha(OUTPUT.read_bytes()),sha(script))
    print('PC candidate only',OUTPUT.name,len(script),sha(script),file=report)

if __name__=='__main__':
    with (HERE/'records/build5.txt').open('x',encoding='utf8') as stream:
        main(stream)
