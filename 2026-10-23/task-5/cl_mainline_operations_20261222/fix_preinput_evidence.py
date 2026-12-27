"""Independent mainline administrative proof. Never visits a server, data or model directory."""
from pathlib import Path
import sys,os,json,hashlib,runpy,re
from datetime import timezone,datetime,timedelta
def require(x):
    if not x:raise ValueError("external receipt mismatch")
def digest(b):return hashlib.sha256(b).hexdigest()
def pack(d):return json.dumps(d,ensure_ascii=True,separators=(',',':'),sort_keys=True,allow_nan=False).encode('ascii')
def check(f,h):
    b=f.read_bytes()
    require(digest(b)==h)
    return b
out=Path(__file__).resolve().parent
t=out.parent
a=t/'cl1330_keyan10/wf/approval22'
pc=a/'preflight13/issue_WF7B241_OWN33_A01'
site=t/'cl131_post_seed2_tools/phase_b/ssh_log/10444_10.4.42.241'
proof=out/'WF7B_PREINPUT_SEAL_20261222.json'
clock=timezone(timedelta(hours=8))
def review():
    saved=check(out/'PC_REFS_R2.txt','78edec8d49b7b649755cdf32836e356740c6991dd9048ee64a17fda15fb96db4')
    refscript=out/'preinput_refs_r2.py'
    check(refscript,'58b5219e7e3f57a26105216207b6544942eb995667c9686a6c397582dfec1a65')
    v=runpy.run_path(str(refscript))
    refs=v['review']()
    require(refs==json.loads(saved))
    grant='691be05e06114040dfe5af1960aaf68fe0e0aae10293b010baf0a0be018b67b8'
    v['record']('WF7B241_OWN33_A01_r6',grant)
    a0=check(pc/'accepted.json','06716ab05517c2c0d8643d43a3695386d62aafeb3d604c74d79f1584e679d697')
    acc=json.loads(a0)
    meta0=check(site/'meta.json','1b96ce9e4fd805ff5fd510be6c42ee6bdce56a7056dac59a1d7914c2148a733a')
    m=json.loads(meta0)
    so=check(site/'stdout.txt','bdcb69ddcc5059f1b7fdd7b1fd69bdf990f78bec114c272cbe98cadf314c70d0')
    se=(site/'stderr.txt').read_bytes()
    require(m['n']==10444 and m['host']=='10.4.42.241' and m['rc']==0 and se==b'' and m['stderr_sha256']==digest(se))
    req=check(pc/'request.sh','331364071d2c8caa1f85127aa115ccd916120788c71ee93c81035dabd1a4d670')
    require((site/'request.txt').read_bytes().replace(b'\r\n',b'\n')==req and m['request_sha256']==digest(req))
    ob=json.loads(so)
    require(pack(ob)+b'\n'==so and digest(so)==m['stdout_sha256'])
    require(dict(result=ob,ssh_meta=digest(meta0),n=m['n'],stdout_sha256=digest(so),request_sha256=digest(req),end=m['end'],exit_code=0)==acc)
    tk=check(pc/'ticket.json','976941408cc2aac8c2847d7db18be0b6dae4354ec49603e5739022beaafd6bb9')
    outer=check(a/'preflight13/host33.py','24cb8796ca3d90a68d43ece8be0b1cde8fdf00322119a41d14982af23900db15')
    inner=check(t/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/own33_pc/own33.py','8b68131d6bb598c4a7668591f41ec5ee6e246eccc7d0bd86add6c1aa0b4bd98b')
    require(all(repr(b).encode() in req for b in [outer,inner]))
    require(b't='+tk.replace(b':false',b':False') in req.splitlines())
    require(pack(ob['ticket'])==tk==pack(dict(item13=refs['item13'],analysis=refs['analysis'],outer=digest(outer),program=digest(inner),issue='WF7B241_OWN33_A01',root_proof='b289aa85936bd292e6926e789f284a1ce7aab60147f57d263877510050b6fe15',truth_join=False,grant=grant)))
    require(check(pc/'accept.reserved','27d97675c02f11d59703d3c454ed6948b0c1236a5aae6fffef9793d185c29524')==pack(dict(n=m['n'],stdout_sha256=digest(so),ticket_sha256=digest(tk))))
    require(ob['root_id']==[2065,34294090,1000090,448] and ob['custody_id']==[2065,34294091,1000090,448])
    require(ob['host']=='newslab-server-241' and ob['root']=='/home/thsxw/wf_nuplan_7b_241_a01' and ob['status']=='MATCHED')
    require(ob['lock_sha']=='9684cef59fd35e384a02beaecfce682cb4aebd55fdf625b0e4a0e046d8a94eee')
    require(ob['receipt_sha']=='33d7b0f184bedbc792c96b9c72a33e0d004a7ec85b8fb3821bf8d822021de081')
    require(ob['done_sha']==digest(pack({k:x for k,x in ob.items() if k!='done_sha'})))
    require(datetime.fromisoformat(m['start']).timestamp()<=ob['completed_ns']/1e9<datetime.fromisoformat(m['end']).timestamp()+1)
    refs['own_base']=dict(accepted=digest(a0),details=ob,log=m['n'],meta=digest(meta0),request=digest(req),stdout=digest(so),source_manifest=1,groups=9,historical_selection_anchors=3,other_files_current=30)
    refs['scope13']=json.loads((out/'WF7B_BINDING_20261222.json').read_bytes())['documents']
    ix=json.loads((a/'issue13_r3/INDEX13.json').read_bytes())
    refs['item_entries']=[o['entry_sha256'] for o in ix['items']]
    refs['analysis_item']=ix['items'][9]['entry_sha256']
    d=json.loads((t/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/preseal13_22/ANALYSIS13.json').read_bytes())
    refs['prior_synthetic_sha256']={name:digest((t/name).read_bytes()) for name in d['synthetic_receipts']}
    refs['scope']=ix['at_signing']
    refs['seal_subject']='Qualified analysis version and supporting records only, before confirmation inputs. Not predictions, evaluation, grant consumption or result approval.'
    refs['sealed_by']='Mainline independent reviewer, delegated by project owner, Codex thread 01a278fd-4f4d-72d1-9018-7cd1f5bd5826'
    refs['seal_method']='Exclusive administrative SHA-256 record and readback, PC Taipei clock. No external timestamp or immutable historical archive claim.'
    return refs
def main():
    require(sys.flags.isolated and sys.flags.no_site and not sys.flags.optimize)
    obj=review()
    if sys.argv[1:]==['--check']:
        print('Reviewed',obj['references'],obj['direct'],obj['synthetic'],obj['own_base']['log'],obj['own_base']['details']['done_sha'])
        return
    if sys.argv[1:]==['--commit']:
        obj['analysis_sealed_at']=datetime.now(clock).isoformat(timespec='microseconds')
        raw=pack(obj)+b'\n'
        with proof.open('xb') as target:
            require(target.write(raw)==len(raw))
            target.flush()
            os.fsync(target.fileno())
    else:
        require(sys.argv[1:]==['--verify'])
        raw=proof.read_bytes()
        obj['analysis_sealed_at']=json.loads(raw)['analysis_sealed_at']
        require(pack(obj)+b'\n'==raw)
    require(proof.read_bytes()==raw and datetime.fromisoformat(obj['analysis_sealed_at']).timestamp()>obj['own_base']['details']['completed_ns']/1e9)
    print('Verified',digest(raw),obj['analysis_sealed_at'])
if __name__=='__main__':main()
