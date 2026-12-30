"""Trace only published software that handles the existing configuration.
Never obtains F.json, deployed values, research subjects, stored releases or journals."""
import ast,hashlib,io,json,re,zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[4]
FILES={
 "93": [
  "cl1326_wf_origin/C2/COLD26C.sh",
  "4ec3d9c56c6e3ca866da2964ba023db917e81d9d716a81176d55626a22beb93e"
 ],
 "94": [
  "cl1327_wf_origin/r3/COLD27.sh",
  "08bd55753b10b07ef177b036914f8d6784d598d2421a1ed6f2217c96b1d2ab07"
 ],
 "98": [
  "cl1306_keyan10/wayformer/sources.py",
  "dea69976e81e7b6943e8fbab3077660e52d2d6cf87cc91e2586f8260b0b5facf"
 ],
 "99": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/cl1038/make_main_release.py",
  "3d76d496af28dc76c54338d9e4e97d196029b9c88b2692c0a2584e62ad44170f"
 ],
 "100": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/cl1162_home/make_main_release.py",
  "1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80"
 ],
 "102": [
  "cl1306_keyan10/wayformer/binding.py",
  "3da305fc6688ae44743d6dc8e7df0d463946ca5a256c5ccca02dda025e0f0869"
 ],
 "103": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/origins_i.py",
  "1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392"
 ]
}
def ck(k,w,g):
    print(k,'expected',w,'observed',g,'MATCH' if w==g else 'HOLD',file=o,flush=True)
    if w!=g:raise SystemExit(2)
def sha(b):return hashlib.sha256(b).hexdigest()
def source(i):
    f,pin=FILES[str(i)]
    b=(T/f).read_bytes()
    ck('source '+str(i),pin,sha(b))
    return b.decode('utf-8-sig')
def field(s,name):
    return ast.literal_eval(next(n.value for n in ast.parse(s).body if isinstance(n,ast.Assign)
                            and getattr(n.targets[0],'id','')==name))
def show(tag,s,pat):
    for i,line in enumerate(s.splitlines(),1):
        if re.search(pat,line) and len(line)<285:
            safe=re.sub(r'/(?:home|mnt|var|root|data|tmp|opt|media|work|srv|vol)/[^\x22\x27\s]*','<location>',line)
            print(tag,i,re.sub('[a-f0-9]{20,}','<id>',safe),file=o)
def run():
    r=field(source(103),'ROUTE')
    # The two cold installers embed the same named public code manifest.
    # Compare both without opening non-code files or enumerating the ZIP.
    for n in (93,94):
        raw=field(source(n).splitlines()[13],'RAW')
        h,encoded=raw['FILES.json']
        m=bytes.fromhex(encoded)
        ck(str(n)+' manifest ref and bytes',True,h==sha(m)==r['manifest_pin'])
        pins=json.loads(m)
        ck(str(n)+' F exact first-read ref',True,pins['F.json']==r['pins']['F'])
        print('published Python entries',n,sorted(k for k in pins if k.endswith('.py')),file=o)
        h,encoded=raw['WF_O_ENTRY.zip']
        b=bytes.fromhex(encoded)
        ck('software archive ref',True,h==sha(b))
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            ck('manifest vs software',True,z.read('FILES.json')==m)
            # Read only named ordinary Python sources bound by this very manifest.
            for filename,h in sorted(pins.items()):
                if not filename.endswith('.py'):continue
                code=z.read(filename)
                ck('published module '+filename,True,h==sha(code))
                show(filename,code.decode('utf8'),r'F\.json|F_PIN|f_spec|f_bytes|f_config|Fbytes|header.{0,28}ledger/INDEX|def .*config')
        verifier=bytes.fromhex(raw['receipts.py'][1])
        ck('receipt ref',True,sha(verifier)==raw['receipts.py'][0])
        show('receipts.py',verifier.decode('utf8'),r'F\b|F_PIN|F_bytes|header|model|set\(')
    for i in (98,99,100,102):
        show(i,source(i),r'F\.json|def |release\s*=|base = dict|seal\[.files')
    print('Scope: only named release code, no output read. A reader or hash is not a complete writer.',file=o)
    print('RESULT: PASS',file=o)
with (D/'records/config_chain.txt').open('x',encoding='utf8',newline='\n') as o:run()
