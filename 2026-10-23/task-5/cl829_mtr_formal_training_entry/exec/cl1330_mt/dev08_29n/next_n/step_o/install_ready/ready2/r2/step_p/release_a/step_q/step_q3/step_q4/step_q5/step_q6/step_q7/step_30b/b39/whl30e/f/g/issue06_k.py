"""P06 / 30K first use only. In the original trusted holder's Python process.

No network, credentials, shell execution, permissions or artificial approvals.
The coordinator authenticates external originals and the actual issue window.
An exception ends this instance. No implicit retry or retry under a fresh ID.
"""
import builtins
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
from types import ModuleType

PINS = {
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1192": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py",
    "4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1248": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/RUNTIME_06H.json",
    "a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"
  ],
  "1280": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/close06_i.py",
    "5d53bd106245d087bcea4fb540fb1370386e82d5f2c53e1b9c013b7903676c65"
  ],
  "1301": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/pack_30i.py",
    "1427f064b03ce303bc0ccfb1ce5714cc7d46be961ee5b793f286b33b6ada53c0"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "1308": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/READY_06_I.json",
    "dd7876efcda30d2ce124f2cb8600397086e1f4a1d04db677099cad7d62c8c987"
  ],
  "1310": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/c06/custody/reference.json",
    "ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef"
  ],
  "1354": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/join_30j.py",
    "1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c"
  ],
  "1397": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/enter_request06_j.py",
    "c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"
  ],
  "3206": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "6110": [
    "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
    "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
  ],
  "6123": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py",
    "aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"
  ],
  "6129": [
    "cl1332_mtr_nuplan_118/primary_29a/entry29.py",
    "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"
  ],
  "6731": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py",
    "18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e"
  ],
  "6732": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py",
    "ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99"
  ],
  "8705": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
    "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
  ],
  "8864": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
    "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
  ],
  "9068": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
  ]
}

BASE = dict(step='01_s06_f3', seed=20261006, purpose='minimum_usability_gate')
ROLES = dict(request='request.json',worker='worker.sh',spec='start.spec.json',probe='start_probe.py')
RUNTIME = 'runtime_expected'
LAYOUT = ('disks','initial','log_meta','costs')


def need(ok, field):
    if not ok:
        raise ValueError(field)


def digest(b):
    need(type(b) is bytes, 'immutable bytes')
    return sha256(b).hexdigest()


def encode(d):
    return (json.dumps(d,ensure_ascii=False,sort_keys=True,separators=(',',':'),
                       allow_nan=False)+'\n').encode('utf-8')


def same(a,b,field):
    need(encode(a)==encode(b),field)


class Sources:
    """Read only named bytes from the holder, reusing them for the pinned compilers."""
    def __init__(self, root, fetch):
        self.root=Path(root)
        self.read=fetch
        self.cache={}
        self.modules={}
        self.names={PurePosixPath(p).name:k for k,(p,_) in PINS.items()}

    def fetch(self,name):
        if name not in self.cache:
            data=self.read(name)
            need(type(data) is bytes,'source buffer')
            self.cache[name]=data
        return self.cache[name]

    def raw(self,i):
        name,pin=PINS[str(i)]
        b=self.fetch(name)
        need(digest(b)==pin,'source '+str(i))
        return b

    def checked(self,files,name):
        return self.raw(self.names[name])

    def module(self,files,name):
        return self.load(self.names[name])

    def load(self,i):
        k=str(i)
        if k not in self.modules:
            path=PINS[k][0]
            src=self.raw(i)
            m=ModuleType(PurePosixPath(path).stem)
            m.__file__=str(self.root/path)
            if k in ('6110','916'):
                # desk and desk29j each import exactly the same pinned prepare.
                prep=self.load(281)
                def linked(name,globals=None,locals=None,fromlist=(),level=0):
                    if name=='prepare' and level==0:
                        return prep
                    return builtins.__import__(name,globals,locals,fromlist,level)
                m.__builtins__=dict(vars(builtins),__import__=linked)
            exec(compile(src,m.__file__,'exec',dont_inherit=True),vars(m))
            self.modules[k]=m
        return self.modules[k]


def released_files(inventory,static,pending,review,launch,admission_pin):
    """Cross-bind exact 27 originals and 5 issue-time controls to the original compiler."""
    need(set(static)==set(inventory['files']) and len(static)==27,'software set')
    need({k:digest(b) for k,b in static.items()}==inventory['files'],'software bytes')
    need(set(pending)==set(inventory['unissued_control']) and len(pending)==5 and
         not set(pending).intersection(static),'dynamic set')
    files={**static,**pending}
    expected=dict(scope=BASE,files={n:digest(b) for n,b in files.items()},
                  launch=digest(launch),issue=admission_pin,authorization=False)
    need(encode(expected)==review,'release inventory')
    return files


def pins(files,launch,binding):
    return dict(launch=digest(launch),bindings=digest(binding),
                **{k:digest(files[v]) for k,v in ROLES.items()})


def read_six(original,readback,received_pins):
    need(set(readback)==set(ROLES)|{'launch','bindings'} and readback==original,
         'same issue bytes')
    actual={k:digest(b) for k,b in readback.items()}
    same(actual,received_pins,'actual six')
    return actual


def render_binding(scope,row,request,admission,inventory):
    """Private six-role review attachment, never a replacement for any authority.
    No self-hash, start event, access number as an actual, or exit fields.
    """
    q=json.loads(request)
    a=json.loads(admission)
    review=json.loads(inventory)
    need(a['request']==digest(request)==review['files']['request.json'] and
         digest(admission)==review['issue'],'binding chain')
    same(a['scope'],BASE,'admission scope')
    same(review['scope'],BASE,'inventory scope')
    return encode(dict(scope=scope,original_row=row,issue_pin=a['issue_pin'],
        owner_pin=a['owner_pin'],desk_pin=a['desk_pin'],reference=a['reference'],
        site=a['site'],expected_station=a['station'],admission=review['issue'],
        files=review['files'],launch=review['launch'],keeper_pin=a['keeper_pin'],
        targets={k:q[k] for k in ('destination','backup','log')},
        a1=q['a1'],groups=q['groups'],gate=q['unlocks'][BASE['purpose']]))


def journal_tail(prior,final,private_copy,number,formal):
    """Only the actual trusted log custodian may supply/see this private buffer.
    Compare the original bytes without newline conversion. No log open or append.
    """
    offset=prior['length']
    need(type(number) is int and number==prior['last']+1==final['last'] and
         type(offset) is int and 0<=offset<len(private_copy)==final['length'] and
         digest(private_copy[:offset])==prior['prefix'] and
         digest(private_copy)==final['prefix'],'journal identity')
    tail=private_copy[offset:]
    purpose=BASE['purpose']
    title=f'\n## 第 {number} 条（CL829 MTR，{purpose}）\n'.encode()
    need(tail.startswith(title),'reservation heading')
    rows=tail[len(title):].split(b'\n')
    need(len(rows)==3 and rows[-1]==b'','only one completed append')
    for buf,kind in zip(rows,('reserved_before_open','closed')):
        row=json.loads(buf)
        need(type(row['timestamp']) is str and row['timestamp'],'timestamp')
        expected=dict(number=number,timestamp=row['timestamp'],event=kind,purpose=purpose,
                      split='dev',formal_sha256=formal)
        need(json.dumps(expected,sort_keys=True).encode()==buf,'journal event')
    return tail


class First06:
    def __init__(self,root,fetch):
        s=self.s=Sources(root,fetch)
        self.vol=s.load(6123).Volumes(s,None,BASE['step'])
        self.observe=s.load(6732)
        self.pack=s.load(6731)
        self.entry=s.load(1397)
        self.material=s.load(1302)
        self.ready=json.loads(s.raw(1308))
        self.runtime=json.loads(s.raw(1248))
        same(self.runtime,json.loads(s.raw(1182))['runtime'],'reviewed runtime')
        same(self.ready['scope'],BASE,'software scope')
        same(self.pack.SCOPE,BASE,'observation scope')
        need(self.ready['reference']==PINS['1310'][1] and
             self.ready['keeper_pin']==PINS['9068'][1],'approved program roles')
        need(self.vol.row['previous']=='custodian_initial' and
             self.vol.row['probe_bytes_sha256']==self.ready['files']['start_probe.py'],'first binding')
        self.state='new'

    def _take(self,phase):
        last,self.state=self.state,'stopped'
        need(last==phase,'sequence')

    def layout(self,observation,*,initial,costs,expected,independent,authority,estimate,proof,now_ns):
        """Use once the environment holder's receive_join_j.receive result and external sources."""
        self._take('new')
        v=self.vol
        obs=deepcopy(observation)
        packets=obs['packets']
        need(obs['authorization'] is False and set(packets)=={'runtime_observed','log_meta','disks'}
             and all(p['origin']==obs['origin'] for p in packets.values()),'observed provenance')
        need(obs['control']['real']==v.control and obs['control']['attempt_absent'] is True,
             'control point')
        same(expected['body'],self.runtime,'runtime baseline')
        env={RUNTIME:expected,'runtime_observed':packets['runtime_observed']}
        route=dict(parents=v.desk.PARENTS,control=v.control,
                   interpreter=json.loads(self.s.raw(3323))['scope_only']['interpreter'])
        need(all(independent[k]['group']==proof['group'] for k in (*LAYOUT,*env)), 'same batch')
        pair=v.receiver.receive(v.admin,v.desk,v.entry,route,env,{k:independent[k] for k in env})
        need(pair['review']['runtime_match']=='PAIR_ONLY','runtime pair')
        disks=dict(disks=packets['disks'],log_meta=packets['log_meta'],initial=initial,costs=costs)
        part=v.receive_first(disks,{k:independent[k] for k in LAYOUT},authority,estimate,proof,now_ns)
        need(part['review']['log_match']=='PAIR_ONLY','head pair')
        self.primary=part['review']['layout']['primary']
        self.initial=deepcopy(initial['body'])
        self.station=self.initial['pc_head']['last']+1
        self.obs=obs
        self.state='layout'
        return dict(primary=self.primary,expected_station=self.station,
                    reference=self.ready['reference'])

    def request(self,*,verified_buffers,approved_gate_ref,issue_pin,reviewed_site_body,reviewed_site_pin):
        """Only after original grant authentication under the actual execution order."""
        self._take('layout')
        self.site_kw=dict(issue_pin=issue_pin,reviewed_site_body=deepcopy(reviewed_site_body),
                          reviewed_site_pin=reviewed_site_pin)
        self.site_bytes=self.material.site('06',self.s.fetch,**self.site_kw)
        self.owner,self.slots,self.raw=self.entry.prepare(self.s.fetch,
            verified_buffers=verified_buffers,primary=self.primary,
            log=self.initial['station_log']['real'],gate=approved_gate_ref)
        self.state='request'
        return dict(request=self.raw,site=self.site_bytes,owner_pin=self.owner,
                    reference=self.ready['reference'],expected_station=self.station)

    def compile(self,*,scope,desk_pin,reviewed_request_pin,reviewed_site_file_pin,admission,admission_pin):
        """Actual holder admission and independent pins arrive here. No later event is requested."""
        self._take('request')
        self.vol.entry._scope(scope,True)
        need(digest(self.raw)==reviewed_request_pin and digest(self.site_bytes)==reviewed_site_file_pin,
             'independent request/site')
        self.scope=deepcopy(scope)
        self.admission=admission
        self.admission_pin=admission_pin
        made=self.material.materialize('06',self.s.fetch,slots=self.slots,
            reviewed_request_pin=reviewed_request_pin,owner_pin=self.owner,desk_pin=desk_pin,
            station=self.station,reviewed_reference_pin=self.ready['reference'],admission=admission,
            admission_pin=admission_pin,**self.site_kw)
        control=made['delta']
        need(control['request.json']==self.raw and control['custody/site.json']==self.site_bytes
             and made['authorization'] is False,'same memory originals')
        root=PINS['1308'][0].rsplit('/',1)[0]+'/c06/'
        fixed={key:self.s.fetch(root+key) for key in self.ready['files']}
        self.launch=made['launch']
        self.files=released_files(self.ready,fixed,control,made['review_inventory'],self.launch,admission_pin)
        self.binding=render_binding(self.scope,self.vol.row,self.raw,admission,made['review_inventory'])
        self.six=pins(self.files,self.launch,self.binding)
        self.state='compiled'
        return dict(controls=dict(self.files),bindings=self.binding,launch=self.launch,
                    inventory=made['review_inventory'],pins=dict(self.six))

    def issue(self,approved):
        """Return the approved in-domain program bytes. No storage, transport, or authority."""
        self._take('compiled')
        same(approved['scope'],self.scope,'approved scope')
        same(approved['pins'],self.six,'approved six')
        need(approved['owner_pin']==self.owner and self.vol.admin.text(approved['recipient']),
             'approved holder')
        same(approved['runtime'],self.runtime,'expected runtime')
        request=json.loads(self.raw)
        same(approved['targets'],{k:request[k] for k in ('destination','backup','log')},'expected layout')
        self.approved=deepcopy(approved)
        self.state='issued'
        return dict(control_root=self.vol.control,controls=dict(self.files),
                    launch=self.launch,bindings=self.binding)

    def handoff(self,*,readback,received,reviewed,environment,keeper,initial,checks,
                historical,current,estimate,proof,now_ns):
        """The coordinator retains sole live dispatch. No read of data, network or command execution."""
        self._take('issued')
        original=dict(launch=self.launch,bindings=self.binding,
                      **{k:self.files[v] for k,v in ROLES.items()})
        actual=read_six(original,readback,received['pins'])
        need(self.owner==reviewed['owner_pin'] and self.scope==reviewed['scope'],'actual receipt')
        same(keeper['pc_head'],self.initial['pc_head'],'retained prefix')
        need(keeper['pc_log_id']==self.initial['pc_log_id'] and
             keeper['custodian']==self.initial['custodian'],'original holder')
        same(keeper['station_log'],self.initial['station_log'],'retained private copy')
        raw,sample=self.observe.final_inputs(self.pack,self.obs,self.scope,actual['request'],
            approved_scope=self.approved['scope'],approved_request=self.approved['pins']['request'])
        status=self.vol.review_first(raw,estimate,proof,now_ns,reviewed=reviewed,environment=environment,
            keeper=keeper,sample=sample,initial=initial,approved=self.approved,received=received,
            checks=checks,historical=historical,current=current)
        need(status=='PC_REVIEW_ONLY','desk review')
        self.state='reviewed'
        return self.launch

    def close(self,*,private_copy,final_head,r,claim,entry,confirm,record,context,
              witness_exit,authenticated_evidence_pin,custody_directory):
        """Separate event after actual external exit. Return only in the authorized private process."""
        self._take('reviewed')
        prior=self.initial['pc_head']
        ref=json.loads(self.s.raw(1216))['fixed']
        suffix=journal_tail(prior,final_head,private_copy,self.station,ref['formal']['sha256'])
        closed=self.s.load(1280).settle(desk=self.s.load(916),prepare=self.s.load(281),
            ref=ref,r=r,admission=self.admission,admission_pin=self.admission_pin,claim=claim,
            entry=entry,confirm=confirm,record=record,context=context,prior_head=prior,
            final_head=final_head,witness_exit=witness_exit,
            authenticated_evidence_pin=authenticated_evidence_pin,custody_directory=custody_directory)
        self.state='closed'
        return closed,suffix
