"""Wayformer P12 simulation only. Deterministic read set fixed by an external software release.
No F.json, real targets, comparisons, START or outer header. No data-dependent paths
other than the already verified indices. All target-world work remains in C4513.
"""
import ast
import numpy as np
from .. import custody_i as c
from ..custody_i import process, document, w, wf, R
from ....wire29h import need, exact, pin, uid, SEEDS
from ....wf29h import _context, _select, fold_of, COLUMNS

PURPOSE = 'P12-29K-Wayformer-WOMD-simulation-only'
ROOTS = ('stage','excluded','history-index','seal','ledger-header','ledger-index','history','trajectory')
FIVE = ('START.json','HEADER.json','S0_COMPARISON.json','ledger/HEADER.json','ledger/INDEX.json')
SOFTWARE = ('binding','order_origin','facts')
MODELS = ('source','checkpoint','config')


def fixed_literal(data,name):
    # Never import or execute the historical producer.
    nodes=[n.value for n in ast.parse(data).body if isinstance(n,ast.Assign)
           and len(n.targets)==1 and getattr(n.targets[0],'id',None)==name]
    need(len(nodes)==1,'WF_METADATA')
    return ast.literal_eval(nodes[0])


def policy():
    # These rows state the required evidence; they are not a ticket.
    p,m,t=R['pins'],R['manifest_pin'],R['code']
    hist=(p['cache'],t['history'],t['storage'])
    seal=(m,p['F'],w.CODE_LOCK,'F_seal','P7')
    book=seal+(p['cache'],t['ledger'],t['storage'],t['adapter'])
    return dict(zip(ROOTS,((p['stage'],R['build']),(p['excluded'],R['build']),hist,seal,
                           book,book,hist,book)))


def verified_software(take):
    root=R['app']+'/'
    manifest=document(take('manifest',root+'FILES.json',R['manifest_pin']))
    need(manifest['F.json']==R['config_pin']==R['pins']['F'],'WF_CONFIG_REF')
    for name,h in R['code'].items():
        path='wfledger/'+name+'.py'
        need(manifest[path]==h,'WF_MEMBER_CODE')
        take('ledger-code',root+path,h)
    pairs=sorted((s.split('/')[1],h) for s,h in manifest.items() if s.startswith('wfledger/')
                 and s.count('/')==1 and s.endswith('.py'))
    need(len(pairs)>=len(R['code']) and all(pin(h) for _,h in pairs),'WF_LEDGER_CODE')
    def extract(name,key):
        file='wayformer/'+name+'.py'
        tab=fixed_literal(take('reference-code',root+file,manifest[file]),key)
        need(type(tab) is dict and set(tab)==set(map(int,SEEDS)),'WF_SEED_SET')
        return tab
    pins,source,origins=(extract(n,k) for n,k in zip(SOFTWARE,('PINS','SOURCE','ORIGINS')))
    refs={}
    for s in SEEDS:
        i=int(s)
        ident,row,parent=pins[i],source[i],origins[i]['F']
        need(parent+'/ledger'==R['roots'][s] and row['action_cache_index_sha256']==R['pins']['cache']
             and row['action_cache'].rstrip('/')+'/INDEX.json'==R['fixed']['cache']
             and all(pin(ident[k]) for k in MODELS+('F_seal',)) and pin(row['header']),'WF_ORIGIN')
        for leaf in ('INDEX','HEADER'):
            need(parent+'/ledger/'+leaf+'.json'==R['fixed'][s[-2:]+'_'+leaf],'WF_STEM')
        refs[s]=(parent,ident,row['header'])
    return w.sha(w.canon(pairs)),refs


def sealed(take,seed,ref):
    root,ident,outer=ref
    md=document(take('seal',root+'/SEAL.json',ident['F_seal']))
    exact(md,'status files shards time','WF_SEAL')
    need(md['status']=='sealed' and type(md['shards']) is int and md['shards']==wf.COUNTS[2],'WF_CENSUS')
    table=md['files']
    exact(table,' '.join(FIVE),'WF_SEAL_MEMBERS')
    for r in table.values():
        exact(r,'bytes sha256','WF_SEAL_ITEM')
        need(type(r['bytes']) is int and r['bytes']>0 and pin(r['sha256']),'WF_SEAL_FIELD')
    need(table['HEADER.json']['sha256']==outer and root+'/ledger'==R['roots'][seed],'WF_SEAL_REF')
    return {key:table[key] for key in FIVE[-2:]}


def projection(seed,ref,table,head,code,b):
    root,ident,_=ref
    model=head['model']
    need(all(model[k+'_sha256']==ident[k] for k in MODELS),'WF_MODEL_REF')
    need(head['cache_sha256']==b.cache_pin and head['code_sha256']==code and
         head['batch_size']==128 and R['roots'][seed]==root+'/ledger','WF_HEAD_REF')
    return dict(seed=int(seed),batch=head['batch_size'],path=root,model=model,cache=b.cache_pin,
                code=code,header={k:v['sha256'] for k,v in table.items()})


def validate_one(seed,root,f,b):
    # Same predicates as wire29h.configuration. Only the projected field source changes.
    need(type(f) is dict and set("seed batch path model cache code header".split()) <= f.keys(),
         "F_REQUIRED")
    need(type(f["seed"]) is int and f["seed"] == int(seed) and type(f["batch"]) is int
         and f["batch"] == 128 and f["cache"] == b.cache_pin and pin(f["code"])
         and uid(f["path"]) and f["path"] + "/ledger" == root, "F_ORIGIN")
    head = f["header"]
    need(type(head) is dict and all(pin(head.get("ledger/" + k + ".json"))
                                   for k in ("HEADER", "INDEX")), "F_HEADERS")
    model = f["model"]
    exact(model, "model epoch checkpoint_sha256 config_sha256 source_sha256 device precision deterministic torch",
          "MODEL_FIELDS")
    need(model["model"] == "Wayformer" and type(model["epoch"]) is int and model["epoch"] == 150
         and model["precision"] == "float32/highest" and model["deterministic"] is True
         and uid(model["device"]) and uid(model["torch"]) and
         all(pin(model[k + "_sha256"]) for k in ("checkpoint", "config", "source")), "MODEL")



class Keeper:
    """Claim the reviewed deterministic rule exactly once in this worker."""
    def __init__(self,consume):
        self.consume=consume
        self.used=set()

    def begin(self):
        consume,self.consume=self.consume,None
        need(callable(consume),'WF_CONSUMED')
        current=consume()
        exact(current,'scope pid executable lock manifest build complete_no_label journal release','WF_CURRENT')
        pid,exe=process()
        need((current['scope'],current['pid'],current['executable'],current['lock'],
              current['manifest'],current['build'])==(PURPOSE,pid,exe,w.CODE_LOCK,R['manifest_pin'],R['build'])
             and current['complete_no_label']==policy() and pin(current['release']),'WF_RELEASE')
        self.journal=current['journal']
        self.code,self.refs=verified_software(self.take)
        self.binding=c.identities(*(self.take(k,R['fixed'][k],R['pins'][k]) for k in ROOTS[:2]))
        return self.binding

    def take(self,role,path,h):
        need(pin(h) and path not in self.used and path!=R['fixed']['F'],'WF_FIXED')
        self.used.add(path)
        self.journal('request',role)
        raw=c._checked(path,h)
        self.journal('verified',role)
        return raw


class Parent:
    """Each ticket is derived here; no caller-provided file or allow-list."""
    def __init__(self,keeper,b):
        self.keeper=keeper
        self.binding=b
        self.anchors=None
        self.expect=[('history-index','cache/INDEX.json',b.cache_pin,R['fixed']['cache'],None)]
        self.ticket=None
        self.attested=False
        self.count=0

    def attest_originals(self,b):
        need(not self.attested and self.keeper.binding is b is self.binding,'WF_AUTHORITY')
        self.attested=True
        return True

    def prove_member(self,role,name,h):
        need(self.attested and self.ticket is None,'WF_ORDER')
        if self.count<7:
            expected=self.expect[self.count]
            need((role,name,h)==expected[:3],'WF_MEMBER_ORDER')
            path,size=expected[3:]
        else:
            i,j=divmod(self.count-7,4)
            need(i<len(self.anchors),'WF_COUNT')
            leaf=self.anchors[i].window_id+'.npz'
            size=None
            if j==0:
                need((role,name)==('history','cache/'+leaf),'WF_HISTORY')
                path=R['fixed']['cache'].rsplit('/',1)[0]+'/'+leaf
            else:
                s=SEEDS[j-1]
                need((role,name)==('trajectory',s+'/ledger/'+leaf),'WF_TRAJECTORY')
                path=R['roots'][s]+'/'+leaf
        self.ticket=(role,name,h,path,size)
        return True

    def read_once(self,role,name,h):
        t,self.ticket=self.ticket,None
        need(t is not None and t[:3]==(role,name,h),'WF_TICKET')
        raw=self.keeper.take(role,t[3],h)
        need(t[4] is None or len(raw)==t[4],'WF_SEALED_SIZE')
        if role=='history-index':
            self.anchors=c._anchors(raw,self.binding)
        self.count+=1
        return raw

    def configure(self):
        self.tables={}
        for s in SEEDS:
            table=sealed(self.keeper.take,s,self.keeper.refs[s])
            self.tables[s]=table
            for leaf in FIVE[-2:]:
                doc=leaf.split('/')[-1].split('.')[0]
                info=table[leaf]
                self.expect.append(('ledger-'+doc.lower(),s+'/'+leaf,info['sha256'],
                                    R['fixed'][s[-2:]+'_'+doc],info['bytes']))
        need(tuple(self.tables)==SEEDS,'WF_SEALS')


class Members(w.Members):
    """Use the same verified header object for reconstruction and index validation."""
    pending=None

    def fields(self,s,b):
        p=self.parent
        t=p.tables[s]
        key=('ledger-header',s+'/ledger/HEADER.json',t['ledger/HEADER.json']['sha256'])
        need(self.pending is None,'WF_HEADER')
        head=super().document(*key)
        self.pending=(key,head)
        return projection(s,p.keeper.refs[s],t,head,p.keeper.code,b)

    def document(self,role,name,h):
        if role!='ledger-header':
            need(self.pending is None,'WF_BUFFER')
            return super().document(role,name,h)
        token,self.pending=self.pending,None
        need(token is not None and token[0]==(role,name,h),'WF_HEADER_ONCE')
        return token[1]


def _cell(b, parent, lock, counts):
    io = Members(b, parent, lock)
    population = w.roster(b, counts)
    cache, axis, store = w.history_index(io, b, population, counts)
    parent.configure()
    cfg = {}
    compact = []
    for seed in w.SEEDS:
        cfg[seed]=io.fields(seed,b)
        validate_one(seed,b.ledger_dirs[len(compact)],cfg[seed],b)
        compact.append(w.index_for(io, seed, cfg[seed], cache, compact[0] if compact else None))
    exact(cfg," ".join(SEEDS),"F_SEEDS")
    need(io.pending is None,'WF_BUFFERS')
    # A complete index per seed is discarded before the next one is decoded.
    result = [[], [], []]
    # Same tags as data["seeds"]. Keys are original full-axis ordinals, not cache rows.
    acts = {s[-2:]: {} for s in w.SEEDS}
    codes = {"S0": 0, "D": 1, "R": 2}
    for row, (sid, i) in enumerate(zip(axis, store)):
        c = cache[i]
        w.need(sid == c["vehicle_day"], "STORE")
        tr, mask = w.history(io, c, compact[0][i][1][0])
        slots, outside = tuple(c["slot_ids"]), tuple(c["candidate_ids"])
        full = w.menu(c)
        actions = tuple((kind, outgoing, incoming) for kind, _, _, outgoing, incoming in full)
        ctx = _context(tr, mask, sum(x is not None for x in slots[1:]), len(outside))
        fold = fold_of(sid)
        if outside:
            kind = np.array([codes[a[0]] for a in actions], dtype=np.int64)
            kind.setflags(write=False)
        for j, seed in enumerate(w.SEEDS):
            raw = io.arrays(seed, c["window_id"], compact[j][i][0])
            top, x = _select(raw, len(actions), ctx)
            if outside:
                # readers39/native.py:39-59,73-89,139. Keep only S0's six modes in metres.
                six = raw["trajectory"][0, :, :30, :2].astype(np.float64, copy=True)
                six.setflags(write=False)
                acts[seed[-2:]][row] = dict(Y=top, kind=kind, M6=six, k0=int(raw["top1"][0]))
            del raw
            result[j].append(dict(key=sid, fold=fold, slots=slots, outside=outside,
                                  actions=actions, top_m=top, x=x))
    w.need(len(io.used) == 7 + 4*len(axis), "MEMBER_COUNT")
    return dict(cell="Wayformer", axis=axis, columns=COLUMNS,
                seeds=tuple((s[-2:], tuple(rows)) for s, rows in zip(w.SEEDS, result))), acts


class Origin(c.Origin):
    def read_cell(self):
        keeper,self._keeper=self._keeper,None
        need(keeper is not None,'WF_CONSUMED')
        b=keeper.begin()
        parent=Parent(keeper,b)
        data,acts=_cell(b,parent,w.CODE_LOCK,wf.COUNTS)
        need(parent.ticket is None and parent.count==7+4*wf.COUNTS[2]
             and len(keeper.used)==20+4*wf.COUNTS[2]
             and tuple(x.key for x in parent.anchors)==data['axis'],'WF_CLOSURE')
        self._anchors=parent.anchors
        keeper.journal('complete','read')
        self.acts=acts
        return data
