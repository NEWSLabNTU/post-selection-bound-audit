from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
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
 "3202": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3203": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "3231": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "3297": [
  "C:/Users/12254/.codex/skills/research-core/SKILL.md",
  "2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
 ],
 "3298": [
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md",
  "c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
 ],
 "3319": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "3352": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/ab_collect_r2.py",
  "9cc86888907f7f932c53e1bd7b12ddb9089edbd0697d79c97c0c2ae425de2e33"
 ],
 "3353": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py",
  "241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c"
 ],
 "3420": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "3500": [
  "cl_mainline_coord_resume_20261226/takeover/P12_METER_FIRST_29K.md",
  "2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f"
 ],
 "3501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_METER_FIRST_29K.txt",
  "6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362"
 ],
 "3502": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_29k.json",
  "d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f"
 ],
 "3503": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/HANDOFF_AB_FIXED_29J.md",
  "36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64"
 ],
 "3504": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv",
  "3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

for i in (3500,3202,3203,3297,3298,3502,3420,3503,3504,3353,3319,3352,3231):
    lines=doc(i) if i==3500 else raw(i)
    if i in (3202,3203,3297,3298):continue
    for j,s in enumerate(lines,1):
        if s.startswith('```claims'):break
        print(i,j,s)
print('RESULT: PASS')
