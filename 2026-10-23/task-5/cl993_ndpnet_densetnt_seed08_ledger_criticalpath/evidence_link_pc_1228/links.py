"""DenseTNT original custodian, inert identity adapters. No I/O, signatures or launch.
The independent reference is pinned by the original custodian before invoking
any provider. A provider must never choose that pin. Deploy nothing from this file.
Only status() is for external delivery. Never print private state or exceptions.
"""
import ast
import hashlib
import json
import re

ATTEMPT = 'DenseTNT-CL1330-T1-a01'
SEEDS = ('20261006','20261007','20261008')
SEED_FIELDS = {'ack','anchor','intake','B1','B2_admin','build','readback'}
ARMS = ('S','N6','S_donor','CG')
class Refuse(Exception):
    pass

def need(ok):
    if not ok:
        raise Refuse('IDENTITY')

def wire(z):
    return json.dumps(z, ensure_ascii=False, sort_keys=True, allow_nan=False).encode('utf8')

def sha(data):
    return hashlib.sha256(data).hexdigest()

def ident(z):
    return sha(wire(z))

def pin(h):
    need(type(h) is str and re.fullmatch('[0-9a-f]{64}',h) and int(h,16))
    return h

def unique(items):
    need(len(dict(items))==len(items))
    return dict(items)

def parse(data, bound, canonical=False):
    need(type(data) is bytes and 0<len(data)<=bound and not data.startswith(b'\xef\xbb\xbf'))
    z=json.loads(data.decode('utf8'),object_pairs_hook=unique,
                 parse_constant=lambda _:need(False))
    need(type(z) is dict and (not canonical or wire(z)==data))
    return z

def index(z):
    need(type(z) is dict and set(z)==set(SEEDS))
    return z

def matched(p,k):
    need(type(p) is int and p==int(k))

def cap(b,n):
    need(type(b) is bytes and len(b)<=n)
    return b

def contract(source):
    # Only the independent, pinned software. Do not import or execute it.
    tree=ast.parse(source)
    def code(fn):
        return next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name==fn)
    def seq(fn,*snippets):
        lines=ast.get_source_segment(source,code(fn))
        pos=0
        for text in snippets:
            i=lines.find(text,pos)
            need(i>=0)
            pos=i+len(text)
    seq('scoring','result=r.fit(', 'j=int(result.s_choice[i])',
        'swaps=[k for k in row["actions"] if k[0]=="R"]',
        '(j>=0)==bool(result.acted["S|F0"][i])',
        'S_action=swaps[j] if j>=0 else None,S_abstain=j<0')
    rows=[n.value for n in ast.walk(code('scoring')) if isinstance(n,ast.Assign)
          and any(isinstance(t,ast.Subscript) and ast.unparse(t)=='row[key]' for t in n.targets)]
    need(len(rows)==1 and isinstance(rows[0],ast.Call) and ast.unparse(rows[0].func)=='dict')
    fields={k.arg for k in rows[0].keywords}
    need(fields=={'C_eval','N6','S','W4','W2','W1','W3','S_action','S_abstain','other_totals'})
    seq('private','p.pop("scenes")','f.write(encode(s)', 'np.savez_compressed(',
        'rows=l.digest(rows),components=l.digest(path)','return l.digest(meta)')
    seq('accepted','l.digest(path)==pin','p["binding"]==binding','p["seed"]==seed',
        'l.digest(rows)==p["rows"]','l.digest(comp)==p["components"]')
    seq('execute','receipts[seed]=private(out,p,z)','runtime.accept(seed,receipts[seed])',
        'accepted(out,seed,receipts[seed],pin)','j=joint(','j["receipts"]=receipts')
    return {a:'WRITER_PAIR_ONLY' if a=='S' else 'NO_DIRECT_GATE_IN_VIEW' for a in ARMS}

class Local:
    """One object per original-role event. Outer durable lock required before any live use."""
    def __init__(self, reference, reference_sha):
        need(sha(cap(reference,65536))==pin(reference_sha))
        self._a=parse(reference,65536)
        a=self._a
        need(a['attempt']==ATTEMPT and a['stage']=='B3-intake')
        for n in ('plan','activation','session','reader','go','worker','tree','code',
                  'registrar','provider','layout','complete','writer'):
            pin(a[n])
        need(type(a['pid']) is int and a['pid']>0)
        for z in index(a['seeds']).values():
            need(set(z)==SEED_FIELDS)
            for h in z.values():pin(h)
        for n in ('ack','intake','readback','build'):
            need(len({z[n] for z in a['seeds'].values()})==3)
        self._used=set()
        self._phase=None
        self._rows={k:dict(ledger='UNVERIFIED',image='UNVERIFIED',member='UNVERIFIED',
                           arm_contract='UNVERIFIED',actual_gates='UNVERIFIED') for k in SEEDS}
        self._cfg=None

    def status(self):
        return json.loads(wire(self._rows))

    def _once(self, name, action):
        if self._phase is not None or name in self._used:
            self._phase='LOCK'
            raise Refuse('LOCK')
        self._used.add(name)
        self._phase=name
        try:
            update=action()
            need(self._phase==name)
            for k in SEEDS:self._rows[k].update(update)
        except Exception:
            self._phase='LOCK'
            raise Refuse('HOLD') from None
        self._phase=None
        return self.status()

    def writer(self, source):
        def action():
            need(sha(cap(source,1048576))==self._a['writer'])
            return dict(arm_contract=contract(source.decode('utf-8-sig')))
        return self._once('writer',action)

    def deployment(self, issued, grant, start):
        # Each argument is an original canonical PC administrative record, never a new credential.
        def action():
            a=self._a
            need(sha(cap(issued,65536))==a['go'])
            j=parse(issued,65536,True)
            need(j['reader']==a['reader'] and j['both']==['118','241'])
            need(sha(cap(grant,1048576))==pin(j['grant']))
            g=parse(grant,1048576,True)
            need(g['model']=='DenseTNT' and g['attempt']==ATTEMPT and g['scope']==g['private_scope']=='T1')
            need(g['activation']==a['activation'] and g['sessions']['241']==a['session'])
            need(g['tree']==a['tree'] and g['layout']==a['layout'])
            need(g['registrar']==a['registrar'] and g['provider_code']==a['provider'])
            need(sha(cap(start,1048576))==pin(g['facts']['241']))
            f=parse(start,1048576,True)
            need(f['host']=='241' and f['attempt']==ATTEMPT and f['session']==a['session'])
            need(type(f['pid']) is int and f['pid']==a['pid'])
            need(f['activation']==a['activation'] and f['entry']==a['worker'] and f['code']==a['code'])
            need(f['layout']==a['layout'] and f['provider_code']==a['provider'])
            need(f['configuration']==pin(g['configuration']))
            for h in index(f['sources']).values(): pin(h)
            self._cfg=g['configuration']
            return dict(image='START_BOUND')
        return self._once('deployment',action)

    def intake(self, take):
        # Existing original registrar supplies one administrative projection per seed.
        # No fallback to intake body, manifest, index, prediction file or receiver.
        def action():
            a=self._a
            for k in SEEDS:
                e=a['seeds'][k]
                z=parse(take('ack-sent',int(k)),65536)
                need(set(z)=={'seed','stage','step','plan','hash','body'})
                matched(z['seed'],k)
                need(z['step']=='ack-sent' and z['stage']==a['stage'] and z['plan']==a['plan'])
                b=z['body']
                need(set(b)=={'seed','payload','footer','manifest','index','intake'})
                matched(b['seed'],k)
                for n in ('payload','footer','manifest','index','intake'):pin(b[n])
                need(ident(b)==z['hash']==e['ack'] and b['intake']==e['intake'])
                # b['payload'] is the historical entire ledger-stream SHA. Do not export it.
            return dict(ledger='HISTORICAL_STREAM_REFERENCE')
        return self._once('intake',action)

    def members(self, independent, take):
        # Conditional only. Independent, originally attested per-seed digest is mandatory.
        # This method does NOT open seed documents, actions, views or components.
        # It compares already authenticated administrative membership projections only.
        def action():
            a=self._a
            need(self._cfg is not None)
            # Missing in the current PC anchor. No record is requested in that case.
            expected=pin(a.get('existing_members_pin'))
            need(sha(cap(independent,65536))==expected)
            z=parse(independent,65536,True)
            need(set(z)=={'attempt','reader','configuration','writer','members'})
            need(z['reader']==a['reader'] and z['attempt']==ATTEMPT)
            need(z['configuration']==self._cfg and z['writer']==a['writer'])
            refs=index(z['members'])
            need(len({pin(x['seed_sha']) for x in refs.values()})==3)
            for k in SEEDS:
                x=refs[k]
                need(set(x)=={'seed','seed_sha','rows','components'})
                matched(x['seed'],k)
                for n in ('seed_sha','rows','components'):pin(x[n])
                # Format of the registrar's original close, not a new close.
                y=parse(take('closed',int(k)),8192,True)
                need(set(y)=={'attempt','grant','config','previous','stage','body'})
                need(y['grant']==a['reader'] and y['attempt']==ATTEMPT and y['config']==self._cfg)
                pin(y['previous'])
                need(y['stage']=='closed-'+k and y['body']==x['seed_sha'])
            return dict(member='ARCHIVED_ADMIN_MAP_ONLY')
        return self._once('members',action)
