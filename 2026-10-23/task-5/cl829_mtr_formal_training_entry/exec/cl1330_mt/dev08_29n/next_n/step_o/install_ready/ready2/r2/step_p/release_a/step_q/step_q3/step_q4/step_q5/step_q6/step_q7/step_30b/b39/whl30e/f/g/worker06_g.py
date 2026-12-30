"""PC byte preparation for the original 01_s06_f3 only. Never sends or starts work.

Only a trusted holder may supply the issued identifier, the independently held final
request digest, the independently reviewed runtime and the approved keeper program.
A caller-provided digest does not authenticate the caller. No storage, access to the
request, remote calls, token generation or authority decisions occur here.
"""
import hashlib
import json
import re
from collections import Counter

STEP = '01_s06_f3'
FIXED = {
  "994": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py",
    "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
  ],
  "996": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json",
    "f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1185": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/F3_LINK_G.json",
    "962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3205": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
    "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
  ],
  "3206": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ]
}
SLOTS = {'@REQUEST_SHA@':3,'@SPEC_SHA@':2,'@ISSUE@':1,'@KEEPER_SHA@':1}
PROBE = 'd09a3a305a915f6a93e9040b8333e1060e41e9351fb445932b3ba176e8082092'


def need(ok,field):
    if not ok:
        raise ValueError(field)


def sha(buf):
    need(type(buf) is bytes,'bytes')
    return hashlib.sha256(buf).hexdigest()


def digest(s):
    return type(s) is str and re.fullmatch('[0-9a-f]{64}',s) and s.strip('0')


def enc(obj):
    # compose.enc and witness.encode, including exactly one final LF.
    return (json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()


def _read(fetch):
    b={}
    for k,(name,version) in FIXED.items():
        buf=fetch(name)
        need(sha(buf)==version,'C'+k)
        b[int(k)]=buf
    return b


def _wire(text,fields):
    need(text.endswith('\n') and '\r' not in text and set(fields)==set(SLOTS),'format')
    need(Counter(re.findall(r'@[A-Z_]+@',text))==SLOTS,'slots')
    return re.sub(r'@[A-Z_]+@',lambda m:fields[m[0]],text).encode('utf-8')


def _source(b):
    row=json.loads(b[3322])['sequence'][0]
    ext=json.loads(b[3206])
    outer=json.loads(b[3205])
    template=json.loads(b[996])
    site=json.loads(b[1182])
    route=json.loads(b[1185])['slots'][STEP]
    spec=ext['spec_template']
    need(row['step']==ext['step']==template['step']==spec['step']==site['scope']['step']==STEP,'step')
    need(row['seed']==spec['seed']==site['scope']['seed']==20261006 and
         row['purpose']==site['scope']['purpose']=='minimum_usability_gate' and
         spec['mode']=='f3' and spec['split']=='dev','purpose')
    need(ext['outer']==row['outer_sha256']==sha(b[3205]) and
         template['base_sha256']==row['extension']['sha256']==sha(b[3206]),'outer')
    probe=outer['UNISSUED_ADAPTER'].encode('utf-8')
    need(sha(probe)==outer['decoded_sha256']==PROBE==row['probe_bytes_sha256'],'probe')
    need(route['entry']['sha256']==sha(b[994]) and route['worker']['sha256']==sha(b[996])
         and route['deployment_candidate']['sha256']==sha(b[1182]),'entry')
    need(spec['bundle']+'/scoring_entries.py'==site['runtime']['modules']['scoring_entries']['path'],'bundle')
    need(spec['control']==route['control'] and spec['manifest']==route['manifest']
         and len(spec['members'])==24,'layout')
    need((spec['request'],spec['issue'],spec['expected_runtime'])==
         ('@REQUEST_SHA@','@ISSUE@','@REVIEWED_RUNTIME@'),'spec roles')
    need(template['keeper_pin'] is None and template['worker_sha256'] is None
         and template['status']=='PC_UNISSUED','template')
    spec['expected_runtime']=site['runtime']
    text=template['worker_template']
    need(sha(b[994]) in text.splitlines()[11] and PROBE in text.splitlines()[5],'call pins')
    return spec, text, probe


def sources(fetch):
    """Inspect the already pinned software, without a real issue, request or keeper."""
    spec,text,probe=_source(_read(fetch))
    # Preserve all unresolved tokens. No ticket or worker is emitted.
    w=_wire(text,{k:k for k in SLOTS})
    return dict(expected_runtime=spec['expected_runtime'],runtime_sha256=sha(enc(spec['expected_runtime'])),
                spec_pending_sha256=sha(enc(spec)),worker_template_sha256=sha(w),
                probe_sha256=sha(probe),worker_sha256=None,keeper_pin=None,authorization=False)


def freeze(fetch,*,issue,request_sha256,keeper06,keeper_pin,reviewed_runtime):
    """For the holder, after independent review. Returns exact bytes in memory only."""
    need(type(issue) is str and re.fullmatch('[A-Za-z0-9_-]+',issue),'issue')
    need(digest(request_sha256),'final request digest')
    need(digest(keeper_pin) and sha(keeper06)==keeper_pin and keeper06.strip(),'keeper06.py')
    spec,text,probe=_source(_read(fetch))
    need(enc(reviewed_runtime)==enc(spec['expected_runtime']),'reviewed runtime')
    spec.update(issue=issue,request=request_sha256)
    spec_raw=enc(spec)
    spec_pin=sha(spec_raw)
    worker=_wire(text,{'@REQUEST_SHA@':request_sha256,'@SPEC_SHA@':spec_pin,
                       '@ISSUE@':issue,'@KEEPER_SHA@':keeper_pin})
    need(not re.search(rb'@[A-Z_]+@',worker),'unfilled')
    return dict(spec_bytes=spec_raw,spec_sha256=spec_pin,worker_bytes=worker,
                worker_sha256=sha(worker),probe_bytes=probe,probe_sha256=PROBE,
                keeper_pin=keeper_pin,request_sha256=request_sha256,authorization=False)


def compare(fetch,*,worker_bytes,spec_bytes,expected_worker_sha256,**approved):
    """Independent recomposition against the submitted exact originals before release."""
    v=freeze(fetch,**approved)
    need(v['spec_bytes']==spec_bytes and sha(spec_bytes)==v['spec_sha256'],'start.spec.json')
    need(v['worker_bytes']==worker_bytes and sha(worker_bytes)==v['worker_sha256']
         and v['worker_sha256']==expected_worker_sha256,'worker.sh')
    return {k:v[k] for k in ('spec_sha256','worker_sha256','probe_sha256','keeper_pin','request_sha256','authorization')}
