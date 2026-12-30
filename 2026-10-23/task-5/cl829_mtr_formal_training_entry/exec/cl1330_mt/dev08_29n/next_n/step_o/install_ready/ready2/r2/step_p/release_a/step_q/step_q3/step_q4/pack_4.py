from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
import base64, io, json, zipfile, types
P={
 "411": [
  "cl131_post_seed2_tools\\tools\\cl131\\native_rows.py",
  "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
 ],
 "412": [
  "cl131_post_seed2_tools\\tools\\cl131\\ledger.py",
  "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
 ],
 "413": [
  "cl131_post_seed2_tools\\tools\\cl131\\semantics.py",
  "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
 ],
 "414": [
  "cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py",
  "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
 ],
 "688": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\install_4.sh.in",
  "3625b0338f6b810e70f4289a937cd72ab5f4a7e25dfe61940fdccb3b617e3110"
 ],
 "689": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\readback_4.py",
  "330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b"
 ],
 "5820": [
  "cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "5821": [
  "cl131_post_seed2_tools\\tools\\cl131\\__init__.py",
  "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"
 ],
 "5822": [
  "cl131_post_seed2_tools\\tools\\cl131\\common.py",
  "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
 ],
 "5823": [
  "cl131_post_seed2_tools\\tools\\cl131\\scoring.py",
  "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ]
}
self_pin()
P['plan']=[str((D/'PLAN_PACK4.md').relative_to(T)),sys.argv[2]]
P['claim']=[str((D/'CLAIMS_PLAN_PACK4.txt').relative_to(T)),sys.argv[3]]
plan=ticket('plan','claim')
ck('plan locks this script',any(sys.argv[1] in row for row in plan),True)
fixed={i:pin(i) for i in [5820,5821,5822,5823,7165,411,412,413,414,688,689]}
S={Path(P[str(i)][0]).name:fixed[i] for i in [5821,5822,5823,7165,411,412,413,414]}
def canonical(x):
    return (json.dumps(x,sort_keys=True,ensure_ascii=True,separators=(',',':'))+'\n').encode('ascii')
def emit(n,b):
    with (D/n).open('xb') as stream:stream.write(b)
    ck('saved '+n,sha((D/n).read_bytes()),sha(b))
rcv=types.ModuleType('readback_4')
exec(compile(fixed[689],'readback_4.py','exec'),rcv.__dict__)
ck('order',list(S),rcv.LEAVES)
ck('A manifest',sha(fixed[5820]),rcv.A)
root='/home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01'
ck('prefix',rcv.ROOT,root)
manifest=[v.split('  ./tools/cl131/',1) for v in fixed[5820].decode('utf-8-sig').splitlines() if '  ./tools/cl131/' in v]
modules={}
meta={}
out=io.BytesIO()
with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_STORED) as z:
    for n,b in S.items():
        ck(n+' release',[h for h,name in manifest if name==n],[sha(b)])
        ck(n+' fixed',rcv.PINS[n],sha(b))
        info=zipfile.ZipInfo('cl131/'+n,(1980,1,1,0,0,0))
        info.create_system=3
        info.external_attr=0o100600<<16
        z.writestr(info,b)
        k='cl131' if n=='__init__.py' else 'cl131.'+n[:-3]
        path=root+'/cl131/'+n
        modules[k]=dict(path=path,real=path,sha256=sha(b))
        meta[n]=[len(b),sha(b)]
        print('MEMBER',k,len(b),b.count(b'\r\n'),sha(b))
bundle=out.getvalue()
ck('release location',rcv.files(),modules)
core=dict(list(modules.items())[:3])
other=dict(list(modules.items())[3:])
three=b'INDEPENDENT_LOCAL_3 '+canonical(core)
release=canonical(dict(kind='CL131_A_P06_29Q4',host=rcv.HOST,scope='SOFTWARE_ONLY_NO_DATA',
    import_root=root,package=root+'/cl131',manifest_sha256=rcv.A,archive_sha256=sha(bundle),
    core=core,companion=other,members=meta,three_sha256=sha(three),
    status='PROPOSED_LOCATION_ONLY',authorization=False))
encoded=base64.b64encode(bundle)
chunks=b'\n'.join(b'    b"'+encoded[i:i+112]+b'"' for i in range(0,len(encoded),112))
wire=fixed[688]
for key,value in [(b'@@SPEC@@',canonical(meta).rstrip(b'\n')),(b'@@ZIP@@',sha(bundle).encode()),
                  (b'@@RELEASE@@',sha(release).encode()),(b'@@BODY@@',chunks)]:
    ck('one slot '+repr(key),wire.count(key),1)
    wire=wire.replace(key,value)
ck('LF request',wire.count(b'\r'),0)
ck('legacy directory absent',b'formal_s20261007' in wire,False)
pins=dict(archive=sha(bundle),release=sha(release),request=sha(wire))
frame=rcv.frame(release,bundle,S)
contact=canonical(dict(pins=pins,host=rcv.HOST,import_root=root,receiver=sha(fixed[689]),
                       three_sha256=sha(three),stdout_sha256=sha(frame),stderr_sha256=sha(b''),
                       ssh_rc=0,wrapper_rc=0,expected_only=True,authorization=False))
for name,b in [('CL131_A_8.zip',bundle),('RELEASE_4.json',release),('THREE_4.txt',three),
               ('INSTALL_CL131_29Q4.sh',wire),('EXPECTED_4.txt',frame),('CONTACT_4.json',contact)]:
    emit(name,b)
print('SOURCE TOTAL',len(S),sum(len(b) for b in S.values()),'PC-ONLY')
self_pin()
print('RESULT: PASS')
