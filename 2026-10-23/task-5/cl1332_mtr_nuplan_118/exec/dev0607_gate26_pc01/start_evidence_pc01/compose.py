"""Build four blocked review envelopes only. No substitution / sending mode."""
import json,hashlib,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
OLD=HERE.parent
TAGS=('01_s06_f3','02_s06_score','03_s07_f3','04_s07_score')
def digest(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def put(n,b):
    with (HERE/n).open('xb') as f:f.write(b)
    print(n,len(b),digest(b))
    return digest(b)
def get(p,h):
    raw=p.read_bytes()
    print(p.name,'observed',digest(raw),'expected',h)
    if digest(raw)!=h:raise ValueError(p.name)
    return raw
def main():
    src=get(HERE/'witness.py','74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158')
    # Unissued JSON payload, never executed. Require explicit positive result (even if helper exits early).
    adapter=src.rstrip(b'\r\n')+b'\n\nif __name__=="__main__":\n    print(before_entry(*sys.argv[1:5],int(sys.argv[5])))\n'
    ph=put('outer.in',enc(dict(UNISSUED_ADAPTER=adapter.decode(),decoded_sha256=digest(adapter))))
    print('decoded adapter candidate',digest(adapter))
    pack=get(OLD/'PACK.sha256','f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793')
    pins={n:h for h,n in (s.split('  ') for s in pack.decode().splitlines())}
    for tag in TAGS:
        def load(role):
            n=tag+'.'+role+'.in'
            return json.loads(get(OLD/'review'/n,pins[n]))
        q=load('request')['UNISSUED_TEMPLATE']
        b=load('bindings')['fixed']
        w=load('worker')['UNISSUED_SCRIPT']
        l=load('launch')['UNISSUED_SCRIPT']
        line,=[z for z in w.splitlines() if z.startswith('ionice ')]
        pre,mainargs=line.split(' '+b['bundle']+'/scoring_entries.py ')
        if not pre.endswith(' -B') or mainargs.split()[0]!=tag.split('_')[-1]:raise ValueError('splice')
        insert="""printf '%s  start_probe.py\\n%s  start.spec.json\\n' 'ADAPTER' '@SPEC_SHA@' | sha256sum -c --quiet
PREFIX ./start_probe.py '@SPEC_SHA@' '@ISSUE@' 'STEP' '@REQUEST_SHA@' "$$" > attempt/start.pin 2> attempt/start.err
read -r seen < attempt/start.pin
test "${#seen}" -eq 64
printf '%s  attempt/START.json\\n' "$seen" | sha256sum -c --quiet
""".replace('ADAPTER',digest(adapter)).replace('PREFIX',pre).replace('STEP',tag)
        marker='set +e\n'
        if w.count(marker)!=1:raise ValueError('missing boundary')
        updated=w.replace(marker,insert+marker)
        spec=dict(issue='@ISSUE@',step=tag,mode=tag.split('_')[-1],seed=b['seed'],
            control=q['run_root'],request='@REQUEST_SHA@',formal=q['formal'],split=q['split'],
            bundle=b['bundle'],manifest=b['manifest'],members=b['members'],expected_runtime='@REVIEWED_RUNTIME@')
        put(tag+'.in',enc(dict(status='PC_UNISSUED',step=tag,base={n:h for n,h in pins.items() if n.startswith(tag+'.')},
            outer=ph,spec_template=spec,worker_template=updated,launch_template=l,worker_sha_rule='@WORKER_SHA@ = hash of newly reviewed final outer worker only',
            primary_call_sha256=digest((line+'\n').encode()))))
if __name__=='__main__':
    with (HERE/'records'/'compose01.txt').open('x',encoding='utf8') as f:
        from contextlib import redirect_stdout,redirect_stderr
        import traceback
        with redirect_stdout(f),redirect_stderr(f):
            try:main()
            except Exception:
                traceback.print_exc()
                raise SystemExit(1)
