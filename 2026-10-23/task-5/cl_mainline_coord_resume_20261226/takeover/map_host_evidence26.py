"""Only old local administrative evidence. No archives expanded. No program imports."""
from pathlib import Path,PurePosixPath
import ast,re,hashlib,json,sys,traceback
pins={"C10":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"C16":["cl131_post_seed2_tools\\phase_b\\ssh_log\\6368_10.4.42.241\\stdout.txt","7189bf6f46009b919e87ec1d9ddd8b725771510e5aa4bddfff06f12bd3ff4bec"],"C25":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\PLAN26.md","dbc953cc6967da3f5504f9de8620a55b5b35f48d53330f9d5bdb88c5accbb6f1"],"C26":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prepare.py","45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"],"C27":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\desk.py","8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"],"C32":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\records\\synthetic01.txt","69bf6efa8836268b4da1c9e92a113af5089be76f48f6cf9656954568d36e7d30"],"C35":["cl1332_mtr_nuplan_118\\exec\\total_1225\\records\\index_all.log","45cba64b4086b28bd552f1247c93a458ea163c0c31db13950b826d30edd8190b"],"C37":["cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d05_disp.sh","af93c6f5a7c8a899b0682401879b536d5c49c207802ff725860b641527b1e53b"],"C38":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\candidate_manifest.json","06ba8b10a989ac8b6b627cfbfb9c5b4058e3d365dce281c426b276caac3596cc"],"C39":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\candidate_manifest.json","f18456724ebc63acce030785282a577a134416d0d43a15081afb0ca16c83956a"],"C42":["cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh","3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"],"C46":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\HANDOFF_DEV0607_PC26.md","223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"],"C48":["cl1001_wayformer_s07_s08_f3_scoring_prep\\exec\\gen_real_f3.py","ef29b3e02041055af83e7833794cd692fde41ff27d250463412d589ab50fcb0d"],"C49":["cl1001_wayformer_s07_s08_f3_scoring_prep\\exec\\gen_real_score.py","5fafb72a86e7714537f9f4f1c39efbb3a7ed58aa59b43f5a286e3a9ef59bf892"],"C55":["cl1001_wayformer_s07_s08_f3_scoring_prep\\records\\real_score_s07_01\\release_fields.json","0b898c82969350fbb3692bb4c56f4f06c939fe03543314d8bc3609636cc95108"],"C59":["cl1332_mtr_nuplan_118\\exec\\EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md","10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"],"C64":["cl1332_mtr_nuplan_118\\exec\\site241\\remote\\r03_full.sh","454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"],"C69":["cl1332_mtr_nuplan_118\\exec\\site241\\out\\c30_disk_01.txt","74562573cda17ac99ff79a54d93c1133ba89cd5a9ce79ad8afc38e97f1e59a7a"],"C86":["cl1332_mtr_nuplan_118\\exec\\site241\\out\\d03_scoring_r3_01.txt","1d69178f78295e0faf0802c3e6218894daa2b9d4357c869039b57303de0e7a69"],"C87":["cl1001_wayformer_s07_s08_f3_scoring_prep\\records\\real_f3_s07_01\\prelaunch_s07_241.sh","eb47c6883e7e193019dc12578ad036d4b33474d0e0c0e4274e721458a2a6f8e8"],"C88":["cl1001_wayformer_s07_s08_f3_scoring_prep\\records\\real_score_s07_01\\prelaunch_s07_241.sh","790f4576e831edf9f6c6ebefc1b18f5c21b401401aa1b26e3b386f7ab44a63e5"]}
def eq(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b: raise ValueError(k)
def one(p,s):
    r,=re.findall(p,s,re.M)
    return r
def main():
    src={}
    for k,(path,pin) in pins.items():
        b=Path(path).read_bytes()
        eq(k+' '+path,hashlib.sha256(b).hexdigest(),pin)
        src[int(k[1:])]=b.decode('utf-8-sig').replace('\r\n','\n')
    for i in (37,42):
        buf=bytes.fromhex(src[i].split("<<'EOF_B'\n",1)[1].split('\nEOF_B',1)[0])
        eq(str(i)+' outer archive, hash only',hashlib.sha256(buf).hexdigest(),one(r'^echo "([0-9a-f]{64})  \.\./pack_',src[i]))
    inventory={n:h for h,n in re.findall(r'^([0-9a-f]{64})  (\S+)$',src[42],re.M)}
    eq('old deployed list',len(inventory),52)
    eq('old receipt',('FILES_OK 52' in src[86].splitlines(),src[86].splitlines()[-1]),(True,'[ssh_log] #11987 host=10.4.42.241 rc=0'))
    for i,s in [(38,'06'),(39,'07')]:
        folder='bundle_s'+s+'/candidate_01/'
        manifest=json.loads(src[i])
        observed={n[len(folder):]:h for n,h in inventory.items() if n.startswith(folder)}
        check=dict(manifest,**{'candidate_manifest.json':pins['C'+str(i)][1]})
        eq(s+' deployment map differences',sorted(k for k in set(observed)|set(check) if observed.get(k)!=check.get(k)),[])
    oldpy=one(r"^PY = '([^']+)'",src[49])
    newpy=one(r"^PY='([^']+)'",src[26])
    eq('old driver and old preflight',oldpy,one(r"^PY = '([^']+)'",src[48]))
    eq('old preflight Python reference',oldpy+' -B - ' in src[87],True)
    eq('MTR rehearsal and candidate',newpy,one(r'^PY=(\S+)$',src[64]))
    eq('same prefix only',PurePosixPath(oldpy).parent,PurePosixPath(newpy).parent)
    eq('executable spelling',(PurePosixPath(oldpy).name,PurePosixPath(newpy).name),('python','python3.10'))
    eq('historical F3 hostname vs required host',src[16].splitlines()[3],one(r"hostname\(\).+?== '([^']+)'",src[10]))
    eq('historical scoring request host',json.loads(src[55])['host'],'10.4.42.241')
    for i in (16,87,88,48,49):
        marks=[l[:100] for l in src[i].splitlines() if re.search(r'__version__|version_info|sys\.version|python_version\(|(?:numpy|h5py)[ =:]+[0-9]',l,re.I)]
        print('local version field occurrences only',i,marks)
    rows=[l for l in src[35].splitlines() if l.startswith('INDEX ')]
    eq('four planning inputs',len(rows),4)
    for row in rows:
        fields=row.split()
        eq('volumes '+fields[2],fields[-4:],['windows','2915','actions','2563170'])
    for mode in ('f3','score'):
        old=ast.literal_eval(one('^estimated bytes only '+mode+' (.+)$',src[32]))
        n=int(rows[0].split()[-1]) if mode=='score' else 0
        windows=int(rows[0].split()[-3]) if mode=='score' else 0
        common=(n+windows)*8192+268435456
        eq(mode+' assumptions only',old,dict(primary=common+4096*n,backup=common,control=67108864))
    print('PC source references only. No evidence for the current interpreter, mounted devices or the worker process.')
if __name__=='__main__':
    try:main()
    except Exception:
        traceback.print_exc(file=sys.stdout)
        sys.exit(1)
