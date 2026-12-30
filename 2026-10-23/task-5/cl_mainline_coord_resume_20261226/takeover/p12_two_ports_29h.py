from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "4047": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_FIRST_PAIR_29H.md",
  "fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067"
 ],
 "4048": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_FIRST_PAIR_29H.txt",
  "84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c"
 ],
 "4057": [
  "cl1329_keyan11/primary_29a/p12_29h/CONTRACT_P12_29H.md",
  "9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c"
 ],
 "4058": [
  "cl1329_keyan11/primary_29a/p12_29h/CLAIMS_CONTRACT_P12_29H.txt",
  "6929085c0b8be9b67e202e017fae20286e9d999643b2d3594ba8e19024bbc039"
 ],
 "4081": [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 "4108": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/autobot_p12.py",
  "491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365"
 ],
 "4109": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/PLAN_AB_P12_29H.md",
  "5ae8e42a9c1cd0a45b08bccd91cff4cd8bcb3d195a1b9863f889246718b7bde6"
 ],
 "4110": [
  "cl1328_wf_origin/p12_29h/wf29h.py",
  "9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"
 ],
 "4111": [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 "4112": [
  "cl1328_wf_origin/p12_29h/PLAN.txt",
  "9d6773d21285b5ad97223583372e3b78adf81c70ab4b044287949c09a09d0a83"
 ],
 "4119": [
  "cl1328_wf_origin/p12_29h/records/verify29h.txt",
  "56ffa0ce650ca0f95b100a2918cfe632f5a11ac93a2c73f3ee064f3c38d491d5"
 ],
 "4120": [
  "cl1328_wf_origin/p12_29h/verify29h.py",
  "7e9ed911a1dfd3af5336087fa1f6d2fe0dbc1c266a42a9feddf0721cf5f2e508"
 ],
 "4121": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/HANDOFF_AB_P12_29H.md",
  "2cfd093645709ea712a01cc58f413a453304985e6adfff5649adf2cbb6d1c98b"
 ],
 "4122": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/CLAIMS_HANDOFF_AB_P12_29H.txt",
  "3fd1b7a690d4869aaa653111c50e2deae0f973daa48e01d666f72fa91f2de55b"
 ],
 "4123": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/records/synthetic_first.txt",
  "9ef863c2d48adef94cedc97793e45a0496985bdb8a0671592f4b274876d3a8ac"
 ],
 "4124": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/check_autobot_p12.py",
  "3f5e0e6a047d78345762b58140f6de0f95f4f2cfaff3f18431a89897b665bcef"
 ],
 "4125": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "4126": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "4127": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "4128": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "4129": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [4047,4057,4121]:pair(j)
import types
from dataclasses import replace
def module(n,i):
    mod=sys.modules[n]=types.ModuleType(n)
    mod.__file__=str(Path(pins[str(i)][0]).resolve())
    mod.__package__=n.rpartition('.')[0]
    exec(compile(v[i],mod.__file__,'exec'),mod.__dict__)
    return mod
ab0=[json.loads(s) for s in v[4123].splitlines() if s]
check('AB observations',len(ab0),34)
check('AB expected',all(q['expected']==q['observed'] for q in ab0),True)
check('WF last',v[4119].strip().splitlines()[-3:],['mutations expected 38 observed 38 MATCH','checks 98','RESULT: PASS'])
for n,i in [('exact16',4129),('book16',4128),('plane_29d',4127),('p12_bridge',4125),('shared_target',4126)]:module(n,i)
port=module('intake_h',4081)
a=module('autobot_p12',4108)
fa=module('ab_manual',4124)
pkg=sys.modules['p12_29h']=types.ModuleType('p12_29h')
pkg.__path__=[]
pkg.wire29h=module('p12_29h.wire29h',4111)
pkg.wf29h=module('p12_29h.wf29h',4110)
fw=module('wf_manual',4120)
fw.W=pkg.wire29h
for label,live,width,first,count,dx,dy,phys in [
    ('Wayformer',0,36,32,124,3202000,-6404000,('peer01','01')),
    ('AutoBot',1,20,15,14,15000,0,('obj-1','outside-z'))]:
    if label=='Wayformer':
        f=fw.Fixture(fw.W)
        b=pkg.wf29h._cell(f.b,f,f.lock,fw.COUNTS)
        check('WF fixture uses',len(f.used),16)
    else:
        source,calls=fa.make_source('positive')
        b=a.load_autobot(source,fa.AXIS,fa.CACHE,fa.TOOLS,feature_view='all')
        check('AB fixture uses',len(calls),20)
    c=port.project(b)
    check(label+' live, rows, columns',(c.live,len(c.keys),len(c.columns)),((live,),2,width))
    for j,g in enumerate(c.records):
        z=g[live]
        check(label+' physical key '+str(j),(z.positions[0],len(z.positions),z.actions[0]),(first,count,phys))
        check(label+' displacement mm '+str(j),z.delta[0,0].tolist(),[dx,dy])
        check(label+' unchanged no replacement '+str(j),(g[1-live].positions,g[1-live].delta.shape),((),(0,30,2)))
    # Alter the model output handed to the consumer, not the original test files.
    s=list(b['seeds']); tag,rows=s[2]
    h=list(rows); h[live]=dict(h[live],fold=(h[live]['fold']+1)%5); s[2]=(tag,tuple(h))
    status='returned'
    try:port.project(dict(b,seeds=tuple(s)))
    except ValueError as exc:status=str(exc)
    check(label+' seed-08 single fold mismatch',status,'fold-pair')
print('LOCAL FIXTURES: projected each cell independently. No production authority, no fitting, no site input.')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
