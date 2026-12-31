"""Deferred, in-memory final bytes for the two specified minimum-usability entries.

No shell, SSH, filesystem output, research reader, number allocation or authority.
The original holder must authenticate each input and enforce the original review
and exclusive lease before any dispatch. All digests are checks, never credentials.
"""
import hashlib
import json
from pathlib import PurePosixPath
import re
import types

PINS={
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "870": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/c06/route_7.py",
    "a7e168bcab87a11921ae4bfe037db5ca90220485f46bf0f19a46c64f99825f0b"
  ],
  "883": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/c06/software_706.py",
    "a79430ee9b0d22e23239ee214dc066aaa9e571963399cfb713cbf0f60e35f52f"
  ],
  "893": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_707.py",
    "b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7"
  ],
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "952": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/DEPLOY_06_REVIEW.json",
    "96f96cc8222babb1b4697c131b368b17cf8682793f6e61aee737cb2ec94703da"
  ],
  "996": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/mapped/c06/custody/WORKER_06B.in.json",
    "3cf563b35e61978e2509aef0ffa7bdf55f8d4463586410c469d99a6579502321"
  ],
  "997": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_07B.in.json",
    "0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd"
  ],
  "1182": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/DEPLOY_06_G.json",
    "a8b6b18c3e4fd978d956a26bce4ca4a858cf03e21f6be38cc6dd4d57ff7053a1"
  ],
  "1184": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_07_G.json",
    "14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a"
  ],
  "1215": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1219": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/mapped/c06/keeper06.py",
    "deb7ab7d3f23e2f64c8b8205c1642cdff578e96178db91ad60fc92661302638d"
  ],
  "1254": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in",
    "a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e"
  ],
  "1255": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
    "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
  ],
  "1256": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in",
    "0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f"
  ],
  "1257": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py",
    "baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1"
  ],
  "1279": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker07_i.py",
    "43ffc74df9224eff1994f8ad83f24e48c4f45e040ffe9d999805daaf1f4c539f"
  ],
  "1301": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/mapped/pack_30i.py",
    "8d2c0903b53ecfc3440f6ef7dfdc48c804385f18a24a59ffe17cc620fc947227"
  ],
  "3206": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
  ],
  "7696": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
    "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
  ],
  "7697": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
    "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
  ],
  "8631": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/mapped/worker06_g.py",
    "82cce6d80285d0a7451ec603886fc0b8b5a5f89f7fc5f6fe7eb3cb19ae72a1b7"
  ]
}
INDEX={'06':('01_s06_f3',20261006,1215,1216,1219,3206,8631,883,1182),
       '07':('03_s07_f3',20261007,1254,1255,1257,1256,1279,893,1184)}


def require(ok,why):
    if not ok:
        raise ValueError(why)


def h(b):
    require(type(b) is bytes,'bytes')
    return hashlib.sha256(b).hexdigest()


def pin(v):
    return type(v) is str and re.fullmatch('[0-9a-f]{64}',v) and v!='0'*64


def encode(v):
    return (json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False,
                       separators=(',',':'))+'\n').encode()


def read(fetch,i):
    name,digest=PINS[str(i)]
    b=fetch(name)
    require(h(b)==digest,'C'+str(i))
    return b


def load(fetch,i):
    name=PINS[str(i)][0].rsplit('/',1)[-1]
    m=types.ModuleType(name[:-3])
    exec(compile(read(fetch,i),name,'exec',dont_inherit=True),vars(m))
    return m


def valid_path(name):
    p=PurePosixPath(name)
    return p.root=='/' and '..' not in p.parts and str(p)==name and not re.search(r'[\x00-\x1f]',name)


def request(which,fetch,*,a1_sha256,groups_sha256,primary,log,gate):
    """Only after independent identity and mapping checks, owner approval, volume and log selection.
    primary is the key returned by the original desk.volumes. The other parent is fixed.
    """
    step,seed,qid,bid,*_=INDEX[which]
    q=json.loads(read(fetch,qid))['UNISSUED_TEMPLATE']
    b=json.loads(read(fetch,bid))
    require(b['step']==step and b['fixed']['seed']==seed and set(b['parents'])=={'home','evo'}
            and primary in b['parents'],'selected parents')
    require(valid_path(log) and set(gate)=={'path','sha256'} and valid_path(gate['path']) and
            all(pin(d) for d in (a1_sha256,groups_sha256,gate['sha256'])),'custody inputs')
    q['a1']['sha256']=a1_sha256
    q['groups']['sha256']=groups_sha256
    for role,key in [('destination',primary),('backup','evo' if primary=='home' else 'home')]:
        q[role]=str(PurePosixPath(b['parents'][key])/step)
    q['log']=log
    q['unlocks']['minimum_usability_gate']=dict(gate)
    buf=encode(q)
    require(not re.search(rb'@[A-Z_]+@',buf),'request slots')
    return buf


def site(which,fetch,*,issue_pin,reviewed_site_body,reviewed_site_pin):
    """Independent original review body belongs to this attempt, not an output of the worker."""
    step,_,_,_,_,_,_,software,_=INDEX[which]
    route=load(fetch,870)
    sw=load(fetch,software)
    raw=route.site(sw,read(fetch,7696),read(fetch,7697),read(fetch,952),PINS['952'][1],
                   reviewed_site_body,reviewed_site_pin,step=step,attempt=issue_pin)
    route.check_site(json.loads(raw),step,issue_pin)
    return raw


def materialize(which,fetch,*,slots,reviewed_request_pin,issue_pin,owner_pin,desk_pin,station,
                reviewed_site_body,reviewed_site_pin,reviewed_reference_pin,admission,admission_pin):
    """Build, do not dispatch. Caller supplies signed decisions through the existing holder.
    Admission is the canonical original, not generated by this function. No after-exit fields.
    Return individual bytes and a digest inventory for independent review.
    """
    step,seed,_,_,keeper,extension,composer,_,deployment=INDEX[which]
    require(all(pin(x) for x in (reviewed_request_pin,issue_pin,owner_pin,desk_pin,reviewed_site_pin,
                reviewed_reference_pin,admission_pin)) and type(station) is int and station>0,'anchors')
    q=request(which,fetch,**slots)
    require(h(q)==reviewed_request_pin,'request')
    place=site(which,fetch,issue_pin=issue_pin,reviewed_site_body=reviewed_site_body,
               reviewed_site_pin=reviewed_site_pin)
    pack=load(fetch,1301)
    files,inventory=pack.prepare(which,fetch)
    require(h(files['custody/reference.json'])==inventory['reference']==reviewed_reference_pin,
            'reviewed reference')
    require(h(admission)==admission_pin,'admission digest')
    a=json.loads(admission)
    expected=dict(scope=dict(step=step,seed=seed,purpose='minimum_usability_gate'),
        issue_pin=issue_pin,owner_pin=owner_pin,desk_pin=desk_pin,keeper_pin=h(read(fetch,keeper)),
        request=reviewed_request_pin,reference=reviewed_reference_pin,site=h(place),
        station=station,prior=[] if which=='06' else a['prior'])
    require(admission==encode(expected),'exact admission')
    worker=load(fetch,composer)
    args=dict(keeper_pin=a['keeper_pin'],request_sha256=reviewed_request_pin,
              reviewed_runtime=json.loads(read(fetch,deployment))['runtime'])
    if which=='06':
        args.update(issue=admission_pin,keeper06=read(fetch,keeper))
    else:
        args.update(admission_bytes=admission,admission_pin=admission_pin,keeper07=read(fetch,keeper))
    f=worker.freeze(fetch,**args)
    require(files['start_probe.py']==f['probe_bytes'] and not f['authorization'],'pinned probe')
    pending={'custody/site.json':place,'custody/admission.json':admission,
             'request.json':q,'start.spec.json':f['spec_bytes'],'worker.sh':f['worker_bytes']}
    require(set(pending)==set(inventory['unissued_control']),'control delta')
    raw=json.loads(read(fetch,extension))['launch_template']
    require(raw.count('@REQUEST_SHA@')==raw.count('@WORKER_SHA@')==1,'launcher slots')
    launch=raw.replace('@REQUEST_SHA@',reviewed_request_pin).replace('@WORKER_SHA@',h(pending['worker.sh'])).encode()
    require(not re.search(rb'@[A-Z_]+@',launch),'launcher pending')
    inventory_bytes=encode(dict(scope=expected['scope'],files={k:h(v) for k,v in {**files,**pending}.items()},
                                  launch=h(launch),issue=admission_pin,authorization=False))
    return dict(delta=pending,launch=launch,review_inventory=inventory_bytes,authorization=False,
                static_files=files,static_inventory=inventory)
