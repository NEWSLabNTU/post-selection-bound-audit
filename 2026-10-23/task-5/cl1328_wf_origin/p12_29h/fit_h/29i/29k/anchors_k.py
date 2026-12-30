"""29K: named ordinary software only. No data member is decoded or investigated."""
import ast,hashlib,io,json,zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[4]
FILES={
 "16": [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 "90": [
  "cl1306_keyan10/wayformer/order_origin.py",
  "896c634d259e2fc41e96587e5601e5ba8090c023a57a8af27c123a1290acc133"
 ],
 "94": [
  "cl1327_wf_origin/r3/COLD27.sh",
  "08bd55753b10b07ef177b036914f8d6784d598d2421a1ed6f2217c96b1d2ab07"
 ],
 "98": [
  "cl1306_keyan10/wayformer/sources.py",
  "dea69976e81e7b6943e8fbab3077660e52d2d6cf87cc91e2586f8260b0b5facf"
 ],
 "102": [
  "cl1306_keyan10/wayformer/binding.py",
  "3da305fc6688ae44743d6dc8e7df0d463946ca5a256c5ccca02dda025e0f0869"
 ],
 "103": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/origins_i.py",
  "1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392"
 ],
 "148": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/action_ledger.py",
  "d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(label,expected,observed):
    print(label,'expected',expected,'observed',observed,
          'MATCH' if observed==expected else 'HOLD',file=o,flush=True)
    if expected!=observed:raise SystemExit(2)
def const(src,key):
    vals=[x.value for x in ast.parse(src).body if isinstance(x,ast.Assign)
          and getattr(x.targets[0],'id',None)==key]
    return ast.literal_eval(vals[0])
def run():
    inp={}
    for idx,(file,digest) in FILES.items():
        data=(T/file).read_bytes()
        ck('source '+idx,digest,sha(data))
        inp[int(idx)]=data
    seeds=const(inp[16],'SEEDS')
    origin=const(inp[103],'ROUTE')
    raw=const(inp[94].splitlines()[13],'RAW')
    manifest=bytes.fromhex(raw['FILES.json'][1])
    ck('bound software manifest',True,sha(manifest)==raw['FILES.json'][0]==origin['manifest_pin'])
    h,enc=raw['WF_O_ENTRY.zip']
    b=bytes.fromhex(enc)
    ck('software archive',True,h==sha(b))
    pins=json.loads(manifest)
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        ck('same manifest',True,z.read('FILES.json')==manifest)
        src={}
        for k in ['binding','order_origin','facts','sources']:
            file='wayformer/'+k+'.py'
            src[k]=z.read(file)
            ck('published source '+k,True,sha(src[k])==pins[file])
    print('local and deployed ordinary sources, byte identity only',file=o)
    for k,i in [('binding',102),('order_origin',90),('sources',98)]:
        print(k,i,src[k]==inp[i],file=o)
    ident=const(src['binding'],'PINS')
    source=const(src['order_origin'],'SOURCE')
    paths=const(src['facts'],'ORIGINS')
    ck('same F parent reference only',True,pins['F.json']==origin['config_pin']==origin['pins']['F'])
    ck('same WF action and metadata lock',True,sha(json.dumps([pins['F.json'],origin['pins']['cache'],
       origin['roots']],sort_keys=True,separators=(',',':')).encode())==const(inp[16],'CODE_LOCK'))
    ck('original three',3,len(seeds))
    ck('fixed software entries',True,all(set(k)==set(map(int,seeds)) for k in (ident,source,paths)))
    for j,s in enumerate(seeds):
        i=int(s)
        p=ident[i];f=source[i];path=paths[i]['F']
        ck('original stem '+str(j),True,path+'/ledger'==origin['roots'][s])
        ck('original history '+str(j),True,f['action_cache_index_sha256']==origin['pins']['cache']
           and f['action_cache'].rstrip('/')+'/INDEX.json'==origin['fixed']['cache'])
        ck('ledger and seal pins '+str(j),True,all(len(bytes.fromhex(v))==32 for v in
           (p['F_seal'],p['source'],p['checkpoint'],p['config'],f['header'])))
        ck('same named ordinary binding '+str(j),True,all(p[k]==const(inp[102],'PINS')[i][k]
           for k in ('F_seal','source','checkpoint','config')))
        ck('same named ordinary source '+str(j),True,all(f[k]==const(inp[90],'SOURCE')[i][k]
           for k in ('header','action_cache','action_cache_index_sha256')))
        for doc in ('INDEX','HEADER'):
            ck('original ledger '+doc+' '+str(j),True,path+'/ledger/'+doc+'.json'==origin['fixed'][s[-2:]+'_'+doc])
    ck('seal writer status',True,b"dict(status='sealed', files=rows, shards=len(shards), time=R.now())" in inp[148])
    ck('original release sealing reference',True,b"PINS[seed]['F_seal']" in src['sources'])
    for ix,line in enumerate(src['sources'].decode().splitlines(),1):
        if 65<=ix<=76:print('source record',ix,line.strip(),file=o)
    print('No configuration, receipt values, ledger, input, seal, archive listing, site or secret.',file=o)
    print('RESULT: PASS',file=o)
with (D/'records/anchors_k.txt').open('x',encoding='utf8',newline='\n') as o:run()
