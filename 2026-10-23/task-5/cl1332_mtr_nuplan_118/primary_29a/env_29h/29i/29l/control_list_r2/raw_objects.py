"""P06 29L list delta. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[5]
pins={
 "C6800": [
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_NEXT_29L.md",
  "9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363"
 ],
 "C6801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_NEXT_29L.txt",
  "60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9"
 ],
 "C6803": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_next29l.txt",
  "79a15b5f4129de8c7fab3623e63642af712f24284f83271ccb85553458e86af2"
 ],
 "C6813": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/P06_DEPLOY_DELTA_29L.sh",
  "a968c7455a009c613512c632aace4b6ce026004f9cf14c7c9013b7dd7be84660"
 ],
 "C6814": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/read_delta29l.py",
  "f6947a1b0b27db2325f021f545de3f0c20785fa780482757d7c0b6a57c5dde2f"
 ],
 "C6815": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/accept_next29l.py",
  "4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05"
 ],
 "C6816": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/accept_next29l.txt",
  "1be56697863fd7a9a24c6c89c17ec6f07ff2b927693f1d553bc9082a69f7dabc"
 ],
 "C6818": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/diag_frame29l.txt",
  "80a76adc5a5157a4236d366aca379c5389395f4ea7989ab75ca80095233399b3"
 ],
 "C6820": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/PLAN_ORIGIN_29L.md",
  "4295f2d5ef77535f6d47e2b5e54f7b0ad127439a134591f9f9fd683228a7304e"
 ],
 "C6821": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/CLAIMS_PLAN_ORIGIN_29L.txt",
  "ce1b8097841e6e780ecc46d10225e875569be094f1bda0560cae2508a5fb4a0d"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/raw_objects.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import ast, copy, stat, types, textwrap
    me()
    order=pair('C6800','C6801')
    log('current row',order[4])
    log('previous step 0',lines('C6803')[-1])
    pair('C6820','C6821')
    log('first original',lines('C6816')[-1])
    log('diagnostic',lines('C6818')[-3:-1])
    source={k:raw(k) for k in ('C6813','C6814','C6815','C4607')}
    def names(name):
        node,=[n for n in ast.parse(source['C4607']).body if isinstance(n,ast.Assign)
               and getattr(n.targets[0],'id',None)==name]
        return ast.literal_eval(node.value)
    inner=names('INNER')
    outer=names('OUTER')
    code=source['C6813'].decode('ascii').split("<<'P06_DELTA_PY'\n")[1].rsplit('\nP06_DELTA_PY',1)[0]
    # Only the synthetic fixture definitions, no original test, comparison, shell or real FS.
    fixture=textwrap.dedent('\n'.join(source['C6815'].decode('utf8').splitlines()[326:420]))
    exec(compile(fixture,'original_fixture','exec'),globals())
    fs=Tree('ok')
    rc,row=q.outcome(fs)
    log('fixture raw rc',rc)
    log('fixture raw reads',fs.readers)
    for key in want:
        log('raw candidate',key,repr(row[key]))
        log('raw hand example',key,repr(want[key]))
    log('raw candidate serialization',repr(serial(row)))
    log('raw hand serialization',repr(serial(want)))
    log('raw candidate sha256',sha(serial(row)))
    log('raw hand sha256',sha(serial(want)))
    log('raw type forms',type(row['control_ids'][0]),type(want['control_ids'][0]))
    me()
print('PC original fixture raw values only.')
