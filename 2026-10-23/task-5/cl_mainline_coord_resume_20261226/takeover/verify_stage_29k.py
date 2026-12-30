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
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4640": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/HANDOFF_AB_FIXED_29J.md",
  "36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64"
 ],
 "4641": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/CLAIMS_HANDOFF_AB_FIXED_29J.txt",
  "df719796e89190da97483ed3803f73202a74b21868420fc142b5928db4701d66"
 ],
 "4642": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_29k.json",
  "d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f"
 ],
 "4643": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/worker_ab_29j.py",
  "92250e76597923fbf8649d81b53c5066b4c2315b2d21dae6d1fef65bf0a84ff3"
 ],
 "4644": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv",
  "3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776"
 ],
 "4645": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/launch_ab_29j.sh",
  "e0cb910991d95236b34176cf4bea33e6532f1373263e0d20eae58af7ebb0b7bf"
 ],
 "4646": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/WRITE_ALLOWLIST_AB_29J.tsv",
  "260df19f87cfccb7a6c2cceb2d560529cb3c186f600d08b5f1d7da66201148ef"
 ],
 "4658": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/CODE_MANIFEST.json",
  "c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987"
 ],
 "4660": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_METER_FIRST_29K.md",
  "2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f"
 ],
 "4661": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_METER_FIRST_29K.txt",
  "6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362"
 ],
 "4667": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "4668": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4670": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdeploy29k/FILES.tsv",
  "dd2c4e0a56e37054656fe2dacbf5e1bb15a37f9c97101c9fbfe3a98b23e957aa"
 ],
 "4671": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdeploy29k/build.py",
  "0df041776a4d9d5277c4802d703e9d014028cea0b66bc9d86904d202bdbf499b"
 ],
 "4672": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdeploy29k/install.py.in",
  "bf0a0d728fa5652665802d406c75fee6baf8d44d4027c994ec9be875fd9d6adb"
 ],
 "4673": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdeploy29k/records/build.txt",
  "29475de3a1ac73c128e5f02b3b10c721f055eff360c5b5b8c79bf159c1f76cb9"
 ],
 "4674": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdeploy29k/request.sh",
  "1f246cfee988e751c35014d33ad3793d0723395419ec040f125f814a8fc1403f"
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

for j in [4640,4660]:pair(j)
import zlib
wrap=v[4674]
head,py=wrap.split("<<'PY_AB_29K'\n")
check('shell first',head.splitlines()[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
check('template',py.split('ITEMS = [')[0].rstrip(),v[4672].replace('__BUNDLE__',pins['4670'][1]).rstrip())
mod=ast.parse(py.rsplit('\nPY_AB_29K',1)[0])
check('tail',ast.unparse(mod.body[-1]),'raise SystemExit(main())')
items=ast.literal_eval(mod.body[-2].value)
check('size',len(items),53)
d=dict((k,zlib.decompress(bytes.fromhex(z))) for k,z in items)
check('count',len(d),53)
check('bound',d['admission/AB_29J_STAGE.tsv'],Path(pins['4644'][0]).read_bytes()) if d['admission/AB_29J_STAGE.tsv']!=Path(pins['4644'][0]).read_bytes() else check('bound',True,True)
check('shell',sha(d['launch_ab_29j.sh']),pins['4645'][1])
paths=v[4644].splitlines()[1:]
check('members',len(paths),51)
for idx,r in enumerate(paths):
 f,h=r.split('\t')
 check('bundle '+str(idx),sha(d['t5/'+f])==h==sha(Path(f).read_bytes()),True)
check('bytes',sum(map(len,d.values())),394845)
check('site naming',len([p for p in Path('cl131_post_seed2_tools/phase_b/ssh_log').iterdir() if p.is_dir() and p.name.startswith('12776_')]),0)
check('genuine version',json.loads(v[4658])['versions'],{'numpy':'2.2.6','python':'3.10.22'})
check('root identity',"/home/thsxw/cl436_womd_reader/p12_29j" in v[4645],True)
check('meter intact', 'def _job' in v[4668] and 'def measure' in v[4667], True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
