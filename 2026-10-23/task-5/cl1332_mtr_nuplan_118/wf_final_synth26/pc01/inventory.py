from pathlib import Path
import hashlib, re,sys
from contextlib import redirect_stdout
folder=Path(__file__).resolve().parent
root=folder.parents[2]
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def equals(k,v,expected):
    print(k,'observed',v,'expected',expected,flush=True)
    if v!=expected: raise ValueError(k)
def run():
    d=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_WF_FINAL_TWO_SYNTH_20261226_r2.md'
    c=root/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_WF_FINAL_TWO_SYNTH_20261226_r2.txt'
    equals('receipt',sha(c),'ddbda1ca6a2f7d02195d5036768bf1f070a80dee830368c59d6bf4291838320b')
    equals('dispatch',sha(d),'037ff1fe1a12f1adb0450b76c5c20a8db0a65fb5b1d3e34665f1d35024e4967f')
    files={}
    for row in d.read_text('utf-8-sig').splitlines():
        if ' | sha | ' in row:
            k,_,s,h=row.split(' | ')
            files[k]=root/s[3:]
            equals(k+' '+s,sha(files[k]),h)
    for a,b in [(d,c),(files['C04'],files['C05']),(files['C40'],files['C42'])]:
        t=b.read_text('utf-8-sig').splitlines()
        equals(b.name,t[1],'draft sha256 after fill: '+sha(a))
        equals(b.name,t[-1],'RESULT: PASS')
    for line in files['C27'].read_text('utf-8-sig').splitlines():
        n,h=line.split()
        equals(n,sha(Path.home()/'.codex/skills'/n/'SKILL.md'),h)
    for key,rel,h in [
        ('C50','wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/r2/day_bands.py','6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4'),
        ('C51','wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/r2/stat_inference.py','f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'),
        ('C52','wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/r2/postlabel_analysis.py','a1bf3cd3927e4b8aec116785ebda99137fd1e5c93163b670c5f7b0383f84ab0f'),
        ('C53','wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/secondary22/secondary_r2.py','674851b4ae8682205210cdbd7fb201e494c5f8b2be7a6815d8ef54322c656871'),
        ('C54','wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/cosine22/bands.py','8c87627fe90f8eea1f263895095d5db071ededd6f4b44f603e64840f280a086b'),
        ('C55','cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/cosine7b_pc/cosine4.py','03ba72da94a8545517539392f3db5b4988be54769abcca4d0b844ecaafaf1a19')]:
        files[key]=root/rel
        equals(key+' '+rel,sha(files[key]),h)
    files.update(C56=d,C57=c)
    for k,p in files.items():
        print(k+' | sha | T5\\'+str(p.relative_to(root))+' | '+sha(p))
if __name__=='__main__':
    (folder/'records').mkdir(exist_ok=True)
    with (folder/'records/inventory.txt').open('x',encoding='utf-8') as f,redirect_stdout(f):run()
