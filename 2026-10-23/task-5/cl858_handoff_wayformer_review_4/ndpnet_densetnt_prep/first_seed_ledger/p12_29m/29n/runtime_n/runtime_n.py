"""NDPNet P12. Only the protected launcher may supply the acquisition capability."""
from pathlib import Path
from hashlib import sha256
import sys
D=Path(__file__).resolve().parent
BASE=D.parents[1]/'joint_n/teacher_r3'
def need(ok,msg):
    if not ok:raise ValueError(msg)
def origin():
    path=BASE/'single_r3.py'
    need(sha256(path.read_bytes()).hexdigest()=='cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9','base')
    if 'single_r3' in sys.modules:
        need(Path(sys.modules['single_r3'].__file__).resolve()==path,'base-path')
need(sys.flags.isolated and sys.dont_write_bytecode and 'single_r3' not in sys.modules,'fresh')
origin()
sys.path.insert(0,str(BASE))
import single_r3 as s
origin()
Budget=s.Budget

def expected(ctx,pairs):
    # The independent owner supplies the final ordered support and original anchors,
    # not a preconstructed projection or derived training data.
    rows=tuple(pairs)
    need(rows and all(type(row) is tuple and len(row)==2 and
                      all(type(v) is str and v for v in row) for row in rows),'support-pairs')
    keys,pins=zip(*rows)
    need(len(set(keys))==len(rows)==len(set(pins)),'support-unique')
    return ctx.job.f.link.View(s.NAME,'F0-29',ctx.reader.COLUMNS,keys,pins)

def allowed(o,refs,entries,attested):
    # Only called following pair() with both independently pinned administrative byte strings.
    roles={role:o.REF['INPUTS'][key] for role,key in o.BASE.items()}
    need(len(entries)==len(o.KEYS)==3,'batch')
    for k,e in zip(o.KEYS,entries):
        b=refs[k]
        need(e['seed']==int(k) and e['sha256']==b['payload'] and
             e['manifest_sha256']==b['manifest_sha'],'seed-pair')
        roles['manifest/'+k]=b['manifest_sha']
        roles['stream/'+k]=b['payload']
    need(len(roles)==9 and set(attested)==set(roles),'list')
    for role,pin in roles.items():
        a=attested[role]
        need(a['isolated_no_label'] is True and a['sha256']==pin,'member')
    return roles

def owner_call(o,ctx,teacher,acquire,budget):
    s.resources(budget)
    s.version(teacher)
    def owner(run):
        with acquire(budget) as src:
            need(src.enforced_budget==budget,'resource-scope')
            refs,entries=o.pair(src.reference_bytes,src.landing_bytes,o.PIN,o.REF)
            members=allowed(o,refs,entries,src.members)
            view=expected(ctx,src.final_pairs)
            binding=o.identity(list(zip(view.axis,view.pins)))
            audit=o.Opens(members,src)
            def obtain():
                proj,_=o.project(refs,entries,view,audit,binding)
                need(proj.view is not view and proj.view==view,'view')
                return proj,view
            read=s.ReadOnce(obtain)
            out=run(read)
            need(read.obtain is None and tuple(out)==('AB','none','A','B'),'worlds')
            audit.check()
            o.load_n2.origin()
            s.pinned(True)
            origin()
            src.retain_in_domain(out)
    return owner

def worker(acquire,budget):
    need(sys.argv[1:]==['--p12-meter-worker',s.NAME],'worker-only')
    o,link,ctx,teacher=s.load()
    return link.worker(ctx,owner_call(o,ctx,teacher,acquire,budget),teacher)

def supervise(entry,entry_digest):
    return s.supervise(entry,entry_digest)
