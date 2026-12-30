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
 "C6820": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/PLAN_ORIGIN_29L.md",
  "4295f2d5ef77535f6d47e2b5e54f7b0ad127439a134591f9f9fd683228a7304e"
 ],
 "C6821": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/CLAIMS_PLAN_ORIGIN_29L.txt",
  "ce1b8097841e6e780ecc46d10225e875569be094f1bda0560cae2508a5fb4a0d"
 ],
 "C6830": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/ORDER_29L_R2.txt",
  "68c1bdcffb0e1887ec14196ae6b81ab546050e5487436b2349d9d8d496359c4a"
 ],
 "C6831": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/raw_objects.py",
  "a72fd6218d4d0f1aedab7bc127c11dc4331401d760de2a8296bcdcb7772a5733"
 ],
 "C6832": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/raw_objects.txt",
  "b0b72f4b75f66996e4bb10153aca54cd94c66dfbfdf1ba0ab55488e57cf271c3"
 ],
 "C6833": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/compare_raw.py",
  "d7dee2c9870b9edc88caf6897acb0b02e1278d6d8436ad3d1bfacb172e0a8762"
 ],
 "C6834": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/compare_raw.txt",
  "8138f90e1699ff6f1e6346a36d7f425aa1f501a11422a033150b8cadfb776382"
 ],
 "C6835": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/DIFF_29L_R2.txt",
  "7cd48b2c61234ce30279862a3c4e1025ef6ad2e3f60aebd1f06856ad9c130c75"
 ],
 "C6836": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept_list_r2.txt').open('x',encoding='utf-8') as out:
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
    for k,n,h in [('C6838','PLAN_LIST_R2.md',sys.argv[2]),('C6839','CLAIMS_PLAN_LIST_R2.txt',sys.argv[3])]:
        pins[k]=[str((W/n).relative_to(T)),h]
    pair('C6800','C6801')
    pair('C6820','C6821')
    pair('C6838','C6839')
    source={k:raw(k) for k in pins}
    def row(k,i):
        return source[k].decode('utf8').splitlines()[i-1]
    eq('original first stop',row('C6816',204),'CASE positive.full observed (0, False, True) expected (0, True, True)')
    eq('original representation finding',row('C6834',20),'RESULT: PASS')
    old=source['C6813']
    new=source['C6836']
    a=b'control_ids=controls, files=files)'
    b=b'control_ids=[list(pair) for pair in controls], files=files)'
    eq('single allowed occurrence',old.count(a),1)
    eq('one substitution strictly by byte',new==old.replace(a,b,1),True)
    eq('changed lines',[i+1 for i,(x,y) in enumerate(zip(old.splitlines(),new.splitlines())) if x!=y],[167])
    eq('preserve internal tuple membership','value[:2] not in controls' in row('C6836',131),True)
    eq('preserve internal tuple storage','controls.append(value[:2])' in row('C6836',133),True)
    eq('documented change',source['C6835'].decode('utf8').splitlines()[-2:],
       ['-'+row('C6813',167),'+'+row('C6836',167)])
    patterns={n.targets[0].id:re.compile(ast.literal_eval(n.value.args[0]))
              for n in ast.parse(source['C3895']).body if isinstance(n,ast.Assign) and
              getattr(n.targets[0],'id',None) in ('DENY','RM')}
    eq('wrapper restrictions',sorted(patterns),['DENY','RM'])
    eq('static candidate checks',[k for k,r in patterns.items() if r.search(new.decode('ascii'))],[])
    def names(name):
        n,=[a for a in ast.parse(source['C4607']).body if isinstance(a,ast.Assign)
            and getattr(a.targets[0],'id',None)==name]
        return ast.literal_eval(n.value)
    inner=names('INNER')
    outer=names('OUTER')
    code=new.decode('ascii').split("<<'P06_DELTA_PY'\n")[1].rsplit('\nP06_DELTA_PY',1)[0]
    # Original 58 cases without any change to input, assertions or fault selection.
    cases='\n'.join(source['C6815'].decode('utf8').splitlines()[326:481])
    log('original case block C6815 L327-481, source SHA-256',pins['C6815'][1])
    exec(compile(textwrap.dedent(cases),'unchanged_tests_327_481','exec'),globals())
    raw_first=ast.literal_eval(row('C6832',37).split('raw candidate serialization ',1)[1])
    raw_hand=ast.literal_eval(row('C6832',38).split('raw hand serialization ',1)[1])
    eq('unchanged wire vs both original complete frames',serial(frame)==raw_first==raw_hand,True)
    eq('new frame digest vs original hand',sha(serial(frame)),sha(raw_hand))
    eq('new control type, list elements',list(map(type,frame['control_ids'])),[list,list])
    for k in ['C6813','C6814','C6815','C6816','C6820','C6821','C6836','C6838','C6839']:raw(k)
    me()
    log('RESULT: PASS')
print('P06 29L candidate R2 PC only.')
