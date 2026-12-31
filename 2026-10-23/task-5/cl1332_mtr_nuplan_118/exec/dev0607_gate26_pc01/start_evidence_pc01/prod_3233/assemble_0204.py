"""Dev 02,03,04. In-memory material for the existing independent holders.
No CLI, issuance, transfer, private file lookup, permission or execution.
The caller authenticates the original sources and all issuer/holder arguments.
"""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import PurePosixPath
import re

BASE = 'cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/'
INDEX = 'prestart_admin_1228/BINDINGS_0607_3233.in.json'
VERSION = 'c0b50f5481c38f1af4ba3ce1c66760a5740fb48698645fdddad0a3656a30fa59'
GATE = 'minimum_usability_gate'
NAMES = dict(request='request.json', worker='worker.sh', spec='start.spec.json', probe='start_probe.py')


def need(ok, why):
    if not ok:
        raise ValueError(why)


def sha(b):
    need(type(b) is bytes, 'original bytes')
    return sha256(b).hexdigest()


def wire(x):
    return (json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False,
                       separators=(',', ':')) + '\n').encode('utf-8')


def path(p):
    need(type(p) is str and p.startswith('/') and not p.startswith('//') and
         str(PurePosixPath(p)) == p and '..' not in PurePosixPath(p).parts, 'path')
    return p


def ref(r):
    need(set(r) == {'path','sha256'} and re.fullmatch('[0-9a-f]{64}',r['sha256'])
         and r['sha256'].strip('0'), 'reference')
    return dict(path=path(r['path']), sha256=r['sha256'])


def pair(fixed, *, a1, groups, formal, manifest, provenance, s03, dev_bindings):
    # a1, groups, provenance: tuples (verified original path, immutable file bytes).
    # formal, manifest: (actual verified path, actual verified SHA, metadata view
    # from that very source), never a hash supplied by the holder of the output.
    members = fixed['members']
    need(sha(s03) == members['S03_INPUTS.json'] and
         sha(dev_bindings) == members['dev_bindings.json'], 'source versions')
    inputs = json.loads(s03)
    prov = json.loads(dev_bindings)['provenance']
    need(inputs['a1'] == fixed['a1_identity'], 'S03')
    need(a1[0] == fixed['full'] + '/A1.primary/A1.json' and
         groups[0] == fixed['full'] + '/groups.json', 'pair paths')
    need(fixed['seed'] in (20261006,20261007), 'seed')
    need(type(a1[1]) is bytes, 'A1 bytes')
    doc = json.loads(a1[1].decode('utf-8'))
    need(type(doc) is dict and wire(doc) == a1[1], 'A1 encoding')
    need(doc.get('identities_sha256') == inputs['a1'], 'A1 identity')
    for name in ('windows', 'eval_windows'):
        if name in doc:
            need(type(doc[name]) is int and doc[name] == 795, 'A1 windows')
    if fixed['seed'] == 20261007:
        need('eval_windows' in doc or 'windows' in doc, '07 A1 count')
    fpath, fsha, windows = formal
    need(dict(path=fpath, sha256=fsha) == fixed['formal'], 'formal')
    mpath, msha, scenes = manifest
    need([mpath, msha] == inputs['files']['scene_manifest'], 'manifest')
    need(provenance[0] == prov['path'] and sha(provenance[1]) == prov['sha256'], 'provenance')
    lookup = {}
    for line in provenance[1].decode('utf-8').splitlines():
        row = json.loads(line)
        key = (str(row['scenario_id']), str(row['center_objects_id']))
        name = row['group_name']
        need(lookup.setdefault(key, name) == name, 'ambiguous source')
    expected = {}
    for meta in windows:
        wid, k = meta['window_id'], meta['key']
        need(wid not in expected, 'duplicate window')
        scene = scenes[k['recording_id'], k['anchor_us']]
        expected[wid] = lookup[str(scene['scenario_id']), k['center_id']]
    need(len(expected) == 2915 and len(set(expected.values())) == len(expected), 'full unique')
    need(type(groups[1]) is bytes and groups[1] == wire(expected), 'groups bytes')
    return dict(a1_sha256=sha(a1[1]), groups_sha256=sha(groups[1]))


class Later:
    """s = original mapped issue06_k.Sources(root, fetch), software only.
    Use exactly the current step. Archive is the reconciled desk record sequence.
    """
    def __init__(self, s, step, archive):
        self.s = s
        self.module = s.module
        self.desk = d = s.load(6110)
        i = self.i = d.STEPS.index(step)
        need(1 <= i <= 3 and len(archive) == i, 'order')
        self.step = step
        self.archive = deepcopy(archive)
        self.index = self.raw(INDEX, VERSION)
        rows = json.loads(self.index)['sequence']
        self.row = row = rows[i]
        self.refs = []
        self.raw('PACK.sha256', row['pack_sha256'])
        for n in range(i+1):
            tag = d.STEPS[n]
            name = 'review/'+tag+'.bindings.in'
            b = json.loads(self.raw(name, rows[n]['original']['../'+name]))
            need(b['step']==tag and b['parents']==d.PARENTS, 'step roots')
            self.refs.append(b['fixed'])
            if n < i:
                d.reconcile(n,b['fixed'],self.archive[n])
                if n:
                    need(archive[n]['station']>archive[n-1]['station'], 'station order')
        self.fixed = f = self.refs[i]
        need(row['previous']==archive[-1]['step'], 'previous')
        x = row['extension']
        self.ext = self.raw(x['file'].removeprefix('../'),x['sha256'])
        self.tpl = t = json.loads(self.ext)
        spec = t['spec_template']
        need(t['status']=='PC_UNISSUED' and t['step']==step and spec['seed']==f['seed']
             and spec['manifest']==f['manifest'] and spec['members']==f['members']
             and spec['bundle']==f['bundle'] and spec['formal']==f['formal']
             and t['outer']==row['outer_sha256'] and t['primary_call_sha256']==row['worker_call_sha256'],
             'bound package')
        for name, digest in t['base'].items():
            need(row['original']['../review/'+name]==digest, 'original pin')
            raw = self.raw('review/'+name,digest)
            if name==step+'.request.in':
                self.template = json.loads(raw)['UNISSUED_TEMPLATE']
        outer = json.loads(self.raw('start_evidence_pc01/outer.in',t['outer']))
        self.probe = outer['UNISSUED_ADAPTER'].encode()
        need(sha(self.probe)==outer['decoded_sha256']==row['probe_bytes_sha256'],'probe')
        self.vol = s.load(6123).Volumes(self,None,step)
        self.runtime = deepcopy(spec['expected_runtime'])

    def raw(self,name,pin):
        raw = self.s.fetch(BASE+name)
        need(sha(raw)==pin,name)
        return raw

    def checked(self,files,name):
        # volume29j.route expects logical slot names. The inputs here are the
        # 3233 index and its own extension, not the earlier PC release.
        return {'BINDINGS_0607.in.json':self.index,self.step+'.in':self.ext}[name]

    def request(self, *, verified_buffers, primary, log, gate, score=None, f3=None,
                settled_bytes=None, packing_result=None):
        """After layout. Score uses the independently checked previous primary
        and bytes read back from settled.json. No second ledger read here."""
        q = deepcopy(self.template)
        d = self.desk
        need(primary in d.PARENTS,'layout')
        q['destination'] = d.PARENTS[primary]+'/'+self.step
        q['backup'] = d.PARENTS['evo' if primary=='home' else 'home']+'/'+self.step
        q['log'] = path(log)
        q['unlocks'][GATE] = ref(gate)
        ids = pair(self.fixed, **verified_buffers)
        for k in ('a1','groups'):
            need(q[k]['path']==verified_buffers[k][0],k)
            q[k]['sha256']=ids[k+'_sha256']
        if self.row['mode']=='score':
            q['unlocks']['scoring'] = ref(score)
            need(score['sha256']!=gate['sha256'] and score['path']!=gate['path'],'distinct use')
            prev=self.archive[-1]
            need(prev['copies']['f3'][0]==ref(f3)['sha256'] and
                 prev['seed']==self.fixed['seed'] and prev['formal']==q['formal']['sha256']
                 and prev['identity']==q['identities_sha256'] and
                 PurePosixPath(f3['path']).name=='F3.json', 'F3')
            q['receipts']['F3']=ref(f3)
            need(json.loads(settled_bytes)==packing_result and packing_result['status']=='settled'
                 and packing_result['comparison']=='include'
                 and packing_result['packing_sha256']==q['packing']['sha256']
                 and packing_result['decision_sha256']==q['decision']['sha256']
                 and q['certificate']==self.fixed['certificate'],'settled/include')
            q['receipts']['disposition']['sha256']=sha(settled_bytes)
            self.settled=settled_bytes
        else:
            need(all(v is None for v in (score,f3,settled_bytes,packing_result)), 'gate only')
        self.request_bytes=wire(q)
        need(not re.search(rb'@[A-Z_]+@', self.request_bytes), 'request fields')
        return self.request_bytes

    def compose(self, *, scope, reviewed_request_pin, reviewed_runtime, owner_pin, previous_pin):
        """Independent review bytes only. No live permission is returned."""
        t=self.tpl
        q=json.loads(self.request_bytes)
        issue=scope['issue']
        need(re.fullmatch('[A-Za-z0-9_-]+',issue) and scope['lease'] and
             all(scope[k]==self.row[k] for k in ('step','seed','purpose')), 'issue')
        need(sha(self.request_bytes)==reviewed_request_pin and reviewed_runtime==self.runtime==t['spec_template']['expected_runtime']
             and self.desk.digest(owner_pin) and self.desk.digest(previous_pin), 'independent review')
        spec=deepcopy(t['spec_template'])
        spec.update(request=reviewed_request_pin,issue=issue)
        raw=wire(spec)
        worker=t['worker_template'].replace('@ISSUE@',issue).replace(
            '@REQUEST_SHA@',reviewed_request_pin).replace('@SPEC_SHA@',sha(raw)).encode()
        launch=t['launch_template'].replace('@REQUEST_SHA@',reviewed_request_pin).replace(
            '@WORKER_SHA@',sha(worker)).encode()
        need(not re.search(rb'@[A-Z_]+@',raw+worker+launch),'pending')
        files={'request.json':self.request_bytes,'start.spec.json':raw,
               'start_probe.py':self.probe,'worker.sh':worker}
        if self.row['mode']=='score':
            files['settled.json']=self.settled
        binding=wire(dict(scope=scope,original_row=self.row,owner_pin=owner_pin,
            previous_pin=previous_pin,files={n:sha(b) for n,b in files.items()},
            launch=sha(launch),targets={k:q[k] for k in ('destination','backup','log')},
            unlocks=q['unlocks'],receipts=q['receipts'],a1=q['a1'],groups=q['groups']))
        self.original=dict(launch=launch,bindings=binding,**{k:files[n] for k,n in NAMES.items()})
        return dict(control_root=spec['control'],controls=files,launch=launch,bindings=binding,
                    pins={k:sha(b) for k,b in self.original.items()},authorization=False)

    def review(self, *, reviewed, environment, keeper, actual, approved, received,
               readback, checks, current, raw, estimate, proof, now_ns):
        """Original desk and six actual readbacks. Caller retains actual launch custody."""
        vol=self.vol
        part=vol.admin.project(self.row,reviewed,environment,keeper,actual)
        b=json.loads(self.original['bindings'])
        scope=b['scope']
        need(scope==reviewed['scope']==checks['scope']==proof['scope'] and
             b['previous_pin']==reviewed['previous_pin'] and
             part['prior_head']['last']>=self.archive[-1]['station'] and
             b['targets']['log']==part['log'] and part['request']==sha(self.original['request'])
             and part['expected_runtime']==self.runtime,'same issue')
        need(self.original==readback and
             vol.admin.text(approved['recipient']) and
             approved['recipient']==received['recipient']==checks['recipient'],
             'readback holder')
        pins={k:sha(v) for k,v in self.original.items()}
        for obj in (approved,received):
            need(obj['scope']==scope and obj['runtime']==self.runtime and obj['pins']==pins
                 and obj['targets']==b['targets'] and obj['owner_pin']==b['owner_pin']==reviewed['owner_pin'],
                 'approved set')
        mapped,_=vol._bind(raw,keeper,estimate,proof,now_ns)
        need(self.s.load(6123)._old_view(mapped['volumes'])==part['volumes'], 'same observation')
        state={k:checks[k] for k in ('detached','external_witness','owner_scope','owner_checked',
                'all_dependencies_verified','pending','log_reconciled','current_pin','gate_pin')}
        state.update({k:keeper[k] for k in ('exclusive','womd_clear','unused','in_flight')})
        if self.row['mode']=='score':
            state['prior_f3']=checks['prior_f3']
        primary=self.desk.decide(mapped,self.step)['primary']
        need(b['targets']['destination']==self.desk.PARENTS[primary]+'/'+self.step,'chosen volume')
        triple=lambda x:tuple(x['pins'][k] for k in ('request','worker','launch'))
        state.update(stat=current,fresh=reviewed['fresh_at_handoff'],primary=primary,
                     approved_final=triple(approved),readback=triple(received))
        return vol.review_later(raw,keeper,estimate,proof,now_ns,state,self.archive,self.refs)

    def reconcile(self,r):
        """Only after external exit, using the authenticated original record."""
        self.desk.reconcile(self.i,self.fixed,r)
        need(r['station']>self.archive[-1]['station'] and
             r['request']==sha(self.original['request']), 'same closed step')
