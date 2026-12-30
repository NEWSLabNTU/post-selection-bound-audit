from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[15]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "4730": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/bridge_p.py",
  "97c952ffd1d303495207507ab034809926de0112a5cd6a5f0f73bdf21ff91052"
 ],
 "4732": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/check_bridge.py",
  "248673306a219d0474906fab892215933c84c116c8b5bb15fd45b7576ee3cdb2"
 ],
 "4733": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/PLAN_BRIDGE.md",
  "15452e84abfb8e83a3915a94502962fb0c70ab14d978463b0f3a10e90c05df8e"
 ],
 "4734": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/CLAIMS_PLAN_BRIDGE.txt",
  "269764d560d6bb8ea0bcb1d5c8d7f897a2e145d38bc5da6a704f9a362b9c9505"
 ],
 "4736": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/check_bridge.txt",
  "e3ed9500d89a55c0325917b5534a57b90af7302771429f6ed9051d240f89bc27"
 ],
 "4737": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/diagnose_bridge.py",
  "a02d5165ecf45498b644daa4818cba41b316ae7bdb0e0243aeab317d24d36d77"
 ],
 "4738": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/diagnose_bridge.txt",
  "9999524e2ea73d1a779d3080a9c1b6273098bea87ac76762f1660d6dc448efeb"
 ],
 "4739": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/r2/REASON.txt",
  "c27025418c601deca67cd678962bcb160df52b16b06cf26d15d612f95cf895bb"
 ],
 "4740": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/r2/check_bridge_r2.py",
  "7f519b6478169a2e783e418981e51113d0a6ad528023ad03a6dd5dd7e465da96"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import difflib
for i in ref:raw(i)
a=raw(4732)
b=raw(4740)
print('\n'.join(difflib.unified_diff(a,b,'check_bridge.py','r2/check_bridge_r2.py',lineterm='')))
ck('differences',[n for n,(l,r) in enumerate(zip(a,b),1) if l!=r],[3,165,169])
ck('same directory',(D.parent/'records').resolve(),(T/ref['4732'][0]).parent/'records')
a[2]+='.parent'
for i in (164,168):a[i]=a[i].replace('y,other,read=test_boundary()','y,other,unused_capture=test_boundary()')
ck('complete text equal after three prescribed substitutions',a==b,True)
print('RESULT: PASS')
