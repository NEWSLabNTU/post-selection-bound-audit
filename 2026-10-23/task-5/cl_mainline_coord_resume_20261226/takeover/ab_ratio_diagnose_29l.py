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
 "5121": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ratio_29b/ratio29.py",
  "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
 ],
 "5160": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5305": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/PLAN_AUTOBOT_AUX_29L.md",
  "f86e5d26df059e47357be3ec6eae3221495d4efc9e28772f80233a84ecce550e"
 ],
 "5306": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/check_autobot_projection_29l_r2.py",
  "b77a5f8bc34d0de3b6c0111078399dd2e9fc686daec99c398df8b60720bbcfb7"
 ],
 "5307": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/autobot_projection_29l.py",
  "2f72545e64663eeb69f93cd0dd532649835b7266d2ccf6fa6cc3416862384853"
 ],
 "5308": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/records/r2.stdout.txt",
  "b00ee9ba72aac0e8ad8b6dc11858c91399b12069998ee1dd0b118481aa854b66"
 ],
 "5309": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/records/r2.stderr.txt",
  "9b23712c95537cff2d97927846022ae74b60a0667896038e961e169b627ff521"
 ],
 "5310": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/records/first.stdout.txt",
  "a29bdcfc02e8697d739d7ebf34ac1391bbff739cfdd88f1f16e13ffb89a4b365"
 ],
 "5311": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/records/first.stderr.txt",
  "5c450bc5d753e755dbc82bd397abc6c94edabd28c413fc1c85434d712b5fd4af"
 ],
 "5312": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/records/checker_output_key.diff",
  "e1c1ea86a0dbf675a6ac794c7a00450be96f503003ce281313a1c833a384536d"
 ],
 "5327": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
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

for j in [5160]:pair(j)
from fractions import Fraction as Q
def exact_arrays(f):
    return {a.targets[0].id:ast.literal_eval(a.value) for a in f.body if isinstance(a,ast.Assign)}
tree=ast.parse(v[5306])
a=exact_arrays(next(f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name=='row_tables'))
g=ast.literal_eval(next(x.value for x in tree.body if isinstance(x,ast.Assign) and x.targets[0].id=='PASSED'))
print('old gates and support definition',g,[l for l in v[5306].splitlines() if 'replaceable=int' in l])
d=[sum(Q(s[j]-c[j]) for s,c,u in zip(a['s'],a['cg'],g) if u)/sum(g) for j in range(3)]
h=[sum(Q(h[j]) for h,u in zip(a['h'],g) if u)/sum(g) for j in range(3)]
print('window vectors',d,h)
print('exact means and quotient',sum(d)/3,sum(h)/3,sum(d)/sum(h))
print('binary64 mean-then-divide',float(sum(d)/3),float(sum(h)/3),float(sum(d)/3)/float(sum(h)/3))
print('binary64 direct',float(sum(d)/sum(h)))
print('recorded',v[5308].splitlines()[-1])
print('original procedure', [l for l in v[5327].splitlines() if 'result[0] =' in l], [l for l in v[5121].splitlines() if '_means' in l or 'np.divide' in l])
print('No rerun, verdict not altered')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
