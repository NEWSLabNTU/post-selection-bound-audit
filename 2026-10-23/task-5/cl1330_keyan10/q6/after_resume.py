"""Original Research10 operator. Only after a full PC close.
Rebind the actual original order and observed child for the authorized ordinary aggregate projection.
No job launch, raw input, label or retained file operation.
"""
import os,sys,json,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[1]
Q=T/'cl1330_hp_origin'
U=Q/'pc30_r2'
S=D/'station'
W=S/'Q6-CL1330-a01-resume'
def require(ok):
    if not ok:raise RuntimeError('incomplete close')
def digest(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
    require(p.resolve(strict=True)==p and p.is_file())
    b=p.read_bytes()
    require(digest(b)==h)
    return b
def main(complete_sha,meta_sha):
    require(sys.flags.isolated and sys.dont_write_bytecode and os.name=='posix')
    os.umask(0o077)
    completion=read(W/'complete.json',complete_sha)
    g=json.loads(read(S/'resume_admission.json','2b75cbb0b3bb1c5a886f2c6f85579a63ad3cd2756b1a232d315468f79f1deb44'))
    for name,sha in g['desktop'].items():read(T/name,sha)
    for h,n in (l.split('\t') for l in read(Q/'ac2.tsv','29eb27333abf6faf8acdbd9e46715c0de14264a542bb57f272f6c805c992f416').decode().splitlines()):
        read(Q/'ac2'/n,h)
    read(Q/'site30/paper_after30.py','b69215836dc1badcd012b8bed5d74bf05789241fe8eba2cfbdb84eabe0d1a81e')
    sys.path[:0]=list(map(str,(U,U/'site',Q/'ac2',D,Q/'site30')))
    import authority30 as a,site_entry as s,q6,relay30 as wire,paper_after30 as after
    origin=T/'cl131_post_seed2_tools/phase_b/ssh_log/10195_10.4.42.241'
    meta=json.loads(read(origin/'meta.json',meta_sha))
    require(meta['rc']==0 and meta['n']==10195 and meta['host']=='10.4.42.241' and (origin/'stderr.txt').stat().st_size==0)
    t=S/'Q6-CL1330-a01'
    order=json.loads(read(t/'order.json',g['prior_order']))
    f=json.loads(read(W/'parked.json','999f655072d0a70750df2d6379b587f7703915522af3f8b087b8ab7eccb6d286'))
    require(f['order_sha']==g['prior_order'] and f['mount_sha']==g['schedule']['mount_sha'])
    require(g['run']==order['run'] and g['identity']==order['identity'] and order['branch']=='A')
    p=q6.Plan(g['run'],g['release_sha'],a.ORDER,a.LEAF,a.ROOT+'/WRITE_RECEIPT.json',
         (a.FORMAL,a.ROOT,a.FORMAL+'_launch',a.SITE,a.CACHE),s.EXTENDED)
    log=(T/'cl999_heldout_protected_build_prep/access_log_ho7b/HO7B_LABEL_ACCESS_LOG.md').read_bytes()
    pins=a.approval((D/'OWNER.txt').read_bytes(),(D/'REQUEST.txt').read_bytes(),log[:497],(Q/'ac2.tsv').read_bytes())
    line=(t/'entry').read_bytes()[:-1]
    require(digest(line)==order['start'] and line in log and digest(log)==json.loads(completion)['log'])
    r=dict(mode='real',run_dir=a.FORMAL,run_root=a.ROOT,config=a.SITE+'/label_ac.json',config_sha256=g['config_sha'],
           release=a.SITE+'/RELEASE',release_sha256=p.release,parent_sha256=pins['ho_label.py'],
           evidence_program_sha256=pins['ho_evidence.py'],shared_log_start_line_sha256=order['start'])
    expected=a.C(r)
    require(digest(expected)==order['run_fields'])
    b=s.Binding(g['identity'],g['run'],f['fields'][4],f['fields'][5],order['ev'],expected,a.BUNDLE,'A',order['plan'])
    require(wire.binding_fields(b)==f['fields'] and b.verify(g['identity'],p,g['run'])==r)
    raw=after.desktop(b,(W/'POST_EXIT.json').read_bytes(),(W/'DONE.json').read_bytes(),
        (W/'receipt.json').read_bytes(),completion,digest(log))
    with (W/'summary_authority.json').open('xb') as out:
        require(out.write(raw)==len(raw))
        out.flush()
        os.fsync(out.fileno())
    print('Closed administrative binding',digest(raw),len(raw))
if __name__=='__main__':main(*sys.argv[1:])
