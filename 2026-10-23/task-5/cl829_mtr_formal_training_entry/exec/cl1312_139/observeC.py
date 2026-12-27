"""One interactive administrative observation, no issue and no repetition."""
from pathlib import Path
import hashlib,sys,subprocess,re,json
d=Path(__file__).resolve().parent
r=d.parent/'cl1311_mtr139_r2'
def need(v):
    if not v:raise SystemExit('HOLD: check original evidence')
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def pin(p,h):
    need(p.resolve()==p and digest(p)==h)
def main():
    tag,=sys.argv[1:]
    need(re.fullmatch('c1312[0-9]{3}',tag))
    pin(r/'CHAIN.sha256','8462138db24ff7d5bbaf32e2015e0361e9489e5815115dc8a62aed5a737381a0')
    pin(r/'release.py','36e4129b1851de910696fc3f5cc4bc4197505158b69ea4bd615f6b0acb6bded9')
    pin(r/'release07.json','c4d1a287b35d8c214740d58c41b18ba36e378f52445bb661b9a52c8fbb6b416d')
    pin(d/'link.py','579f82766a16ebddac37068bdb388d6f5aabd70e221eb1e3487d2904502066a8')
    pin(d/'Csample.sh','b3ce6074894fdb304121fa706e9274375b1e3826cdf35869fcf5241b3c61faab')
    out=r/('collect07'+tag+'.out')
    met=d/(tag+'_139.out')
    need(not list(r.glob('collect07'+tag+'.*')) and not list(d.glob(tag+'_139.*')))
    subprocess.run([sys.executable,'-B',str(r/'release.py'),'collect','07',tag],check=True)
    status=json.loads(out.with_suffix('.status').read_bytes())
    need(status['rc']==0 and digest(out)==status['stdout'])
    txt=out.read_text()
    print(txt,flush=True)
    need('START.json fca9daf26d9824be43e7d87598a971c0d6309364ae7c9d4d24c97700b2e806bf' in txt)
    need(not re.search(r'^(HOLD|COMMON_STOP) ',txt,re.M))
    need(all("'rc': 0," in line for line in txt.splitlines() if line.startswith('EXIT_STAGE ')))
    if 'PARENT_EXIT ' in txt:
        need('PARENT_EXIT 0' in txt and 'ADMIN_CLOSED ' in txt)
        return
    need('PARENT_PID 2496744 True' in txt)
    if 'ARM formal ' not in txt or 'ARM certificate ' in txt:return
    need('COUNT formal 5858 3150786' in txt)
    if not re.search(r'^certificate_produce [0-9]+ True$',txt,re.M):return
    if not re.search(r'^COUNT certificate [1-9][0-9]* [0-9]+$',txt,re.M):return
    receipt,=re.findall(r'^formal.json ([0-9a-f]{64})$',txt,re.M)
    subprocess.run([sys.executable,'-B',str(d/'link.py'),'Csample','139',tag],check=True)
    status=json.loads(met.with_suffix('.json').read_bytes())
    need(status['rc']==0 and status['request']==digest(d/'Csample.sh') and status['stdout']==digest(met))
    data=met.read_text()
    print(data,flush=True)
    need('F_RECEIPT_SHA '+receipt in data and 'END_FLAGS []' in data)
    need('TRANSITION_OR_ABSENT' not in data)
if __name__=='__main__':main()
