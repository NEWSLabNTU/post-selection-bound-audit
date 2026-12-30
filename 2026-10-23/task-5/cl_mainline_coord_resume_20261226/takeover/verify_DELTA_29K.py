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
 "4644": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv",
  "3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776"
 ],
 "4657": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/config.json",
  "1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1"
 ],
 "4658": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/CODE_MANIFEST.json",
  "c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987"
 ],
 "4707": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/receive_deploy29k.txt",
  "51411bfd84c947ac9c8e19eec9bb43240e2de9a0bda7f3610a223437dd311d6c"
 ],
 "4710": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/launch_ab_29k.sh",
  "b71639f37ea9a65fe81e020a7c1f6f1616a041bb63259198ea6bfe8ba1fdd89b"
 ],
 "4711": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/worker_ab_29k.py",
  "513545139d439a27785d9e62c109e9c4c700d6c68fd09c0d467a220d65438b1a"
 ],
 "4712": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/source_ab_29k.py",
  "1f5e2de3f049f1781804e69cd0e39f7c33d375b4b65d05dfb76d3ee8dccf55cf"
 ],
 "4713": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/check_ab_29k.py",
  "09f7c6a3c04554e0d880d5622a1fec4be982c2c919be01fd156f615268617dde"
 ],
 "4714": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdelta29k/build.py",
  "a8aebce82faf19188cf95ba8f2782cd91d71ba899cf0dc9a9484f4dd01ea51f3"
 ],
 "4715": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdelta29k/protocol.py",
  "afca12db098980dbd8029543b9a5aa2094145eb538e7308335ce3ec3042db060"
 ],
 "4716": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdelta29k/test.py",
  "030dc4161423493dbf5df15779651b6727781912eb24c8faac1fbbdc5b3cc402"
 ],
 "4717": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdelta29k/PLAN.txt",
  "175616611f95bb18b3f8be110ec652fe070dd3c2d842d6df8245e3a782b855d8"
 ],
 "4718": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdelta29k/records/test.txt",
  "6f8f6f3fd119e4a9c186ecfaa9db04138a7cc7da8c470aaa82fa068b3a457f23"
 ],
 "4719": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/AB_29K_RELEASE.json",
  "33abf84bdad64c32b8fa2162f59ffbe69ad93556e78ecd529dfa01b9cfbd9884"
 ],
 "4720": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/ab_increment_A01.json",
  "906d711f11cfd237898fe95b20d084cec30e9ad2230a7dd0c1d82f7efa78514b"
 ],
 "4721": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdelta29k/A01/FILES.tsv",
  "325b12344be4f7c85816ad6187f3dadcf2ba262a29b30104307ba61769c99a1a"
 ],
 "4722": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdelta29k/A01/request.sh",
  "d18e30942aec2ba6f366a007bb9c247c52bb1275a31f6d17315f2583abbd9ff3"
 ],
 "4723": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r2/meter.in",
  "565cdb36866b1b346f117edaa0a18f44995f5becdc20b66354de746023570406"
 ],
 "4724": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r2/render.py",
  "964229bdd743d7f76d3db3c99fc64da19f15ef50cd83ab64ba7e59a37662f16c"
 ],
 "4725": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r2/PLAN.txt",
  "34959ef0244206befea0fc553baceb327cf4958c4b8825147512a1c65f9b7547"
 ],
 "4726": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/AB_29K_RELEASE_REVIEW.json",
  "8d3aeca61e607c096f6c56d19e60b1d0f3c1196b9c9ee9c7fbfd62eed452abd7"
 ],
 "4727": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/PLAN_AB_29K.md",
  "a61febd91c2ebaa9882ec13d997d4833c85a1e541770cd1a7a6ce1461adea9e2"
 ],
 "4728": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/AB_29K_OVERLAY.sha256",
  "7bba5680230065f279189593c88081b771aeb796018a66069c4d4c22604e6707"
 ],
 "4729": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/render.py",
  "964229bdd743d7f76d3db3c99fc64da19f15ef50cd83ab64ba7e59a37662f16c"
 ],
 "4730": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/meter.in",
  "565cdb36866b1b346f117edaa0a18f44995f5becdc20b66354de746023570406"
 ],
 "4731": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/PLAN.txt",
  "997edbd00506b1dac1e6afe3341cfb2da64827faca1a15f49c3a09e8ca706ad1"
 ],
 "4732": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/check.py",
  "08321dd529e3ab26ed03b7688149e7e9955da58088fe165a59a4e8ed3bb4e8b0"
 ],
 "4733": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/records/first.txt",
  "5a1d83bc3dbc9daa565c879a27fe001f4a50d5f2270968a475091fb46fb80a90"
 ],
 "4734": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/records/rc.txt",
  "43665efe4489cb4d363ad0b1c68598269489a785285fdef89b0dd532bcead568"
 ],
 "4735": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/records/pre.txt",
  "bda1792e97e34406273358c2e5b1ff3e555e32fe2156e4e8b4aab2a65af261d3"
 ],
 "4736": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/records/changes.diff",
  "34f279211280e9b8f103d3c6daecdfe4ec3ef7a6defc2a4a413ece9fa7e78e7d"
 ],
 "4737": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/AB29K01/start.sh",
  "2b589c55cb1e0bc67568bb216bea6ff041595289fc15b8f3d3f9805a2e30f939"
 ],
 "4738": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/AB29K01/status.sh",
  "25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e"
 ],
 "4740": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AB_DELTA_29K.md",
  "274d3dd603cbae66a6daa6019b9eec328c9290ea990447bf9a52997ac3954444"
 ],
 "4741": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AB_DELTA_29K.txt",
  "916b424a96d1d9acb2d24a0b9614aba9f0f49bca61a2063932e8972b0be27ba4"
 ],
 "4742": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12777_10.4.42.241/meta.json",
  "76438f55cd7519707bc4d1e7555e8b6517061ebfc353e06db7fbc52fdf97d7fc"
 ],
 "4743": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12777_10.4.42.241/stdout.txt",
  "1d0b0f6c319b1304de01a11004cdbaba307a1a214ebc1c53a4a45a7ebaf07f93"
 ],
 "4744": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12777_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4745": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12777_10.4.42.241/request.txt",
  "7514b4398c6f2463b0a3a5b713acd7977e17c4e41fc2eb33780883adfe5e1f6f"
 ],
 "4746": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/records/first.stdout.txt",
  "daf1608ecbbcc6d14820c1f73ac33480a710fccba96ca0cc572c281ef5c1a1b7"
 ],
 "4747": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/records/first.stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4748": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/records/first.exit.txt",
  "9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa"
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

for j in [4740]:pair(j)
def meta(base,r,expect_rc=0): 
 m=json.loads(v[base])
 check('request identity',m['request_sha256'],pins[str(r)][1])
 check('logged request LF',v[base+3]==v[r],True)
 check('exit',m['rc'],expect_rc)
 check('stdout digest',m['stdout_sha256'],pins[str(base+1)][1])
 check('stderr digest',m['stderr_sha256'],pins[str(base+2)][1])
 check('stderr empty',v[base+2],'')
 check('host',m['host'],'10.4.42.241')
 print('time',m['start'],m['end'])
 return json.loads(v[base+1])
d=meta(4742,4722)
check('delta',[d[k] for k in ('uid','root_dev_ino','state','files','dirs_added','bytes','bundle_sha256')],[1000090,[2065,36447371],'DELTA_READ_BACK',4,1,15785,pins['4721'][1]])
check('overlay agreed',json.loads(v[4719])==json.loads(v[4726]),True)
check('test',[v[4748].strip(),v[4747],len(v[4746].strip().splitlines())],['0','',12])
check('pinned launcher',all(pins[str(k)][1] in v[4737] for k in [4710,4719]),True)
for k in [4710,4711,4712,4644,4657,4658]:check(str(k),pins[str(k)][1] in v[4719],True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
