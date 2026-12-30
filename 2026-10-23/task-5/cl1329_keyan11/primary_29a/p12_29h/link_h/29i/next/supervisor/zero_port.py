from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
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
 "3353": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py",
  "241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c"
 ],
 "3371": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/HANDOFF_FULL_NEXT.md",
  "a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e"
 ],
 "3372": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/CLAIMS_HANDOFF_FULL_NEXT.txt",
  "db5675fbcc081cdb9337931799f6972d14523589846cbdd680c80b64a92360a1"
 ],
 "3374": [
  "cl_mainline_coord_resume_20261226/takeover/P12_SUPERVISOR_29I.md",
  "6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa"
 ],
 "3375": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_SUPERVISOR_29I.txt",
  "af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516"
 ],
 "3379": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/HANDOFF_AB_LIVE_AND_S0_29I.md",
  "7990e4f716b205954ce37a3e960ee2dd68c341ebf82a39670b48f1d062249b0f"
 ],
 "3397": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/CLAIMS_HANDOFF_AB_LIVE_AND_S0_29I.txt",
  "35ce2664aa455616f3ea3b370d6c16b9ae83258670fa28d0fe745c56829d0d8b"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

doc(3374)
doc(3371)
raw(3353)
pair(T/ref['3379'][0], ref['3379'][1], ref['3397'][1])
print('RESULT: PASS')
