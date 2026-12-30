"""Attach the two reviewed ORIGINAL files to either original F3 reference.
No path scanning, approval, peer inference, program launch or access to task inputs.
The caller supplies only T5-relative software or administrative sources as bytes.
"""
import hashlib
import json

PINS = {
  "1181": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_06_G.in.json",
    "35a1a875ec4f4c0d1f132a962cc99eeaafb924e7418b35487e6755056a10a9d2"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1183": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_07_G.in.json",
    "78dce10acc114e67b3f846ebefdfe07d1e0b223b290d5dd8ae50bb8042e046d8"
  ],
  "1184": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_07_G.json",
    "14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a"
  ],
  "1235": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json",
    "69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"
  ],
  "1261": [
    "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOYMENT_30I.md",
    "1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f"
  ],
  "1262": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOYMENT_30I.txt",
    "a24195c7b00dfa30dbec0e169afca1fc039a14d4a831ec819ec5e7d1c9075bc2"
  ],
  "1263": [
    "cl_mainline_coord_resume_20261226/takeover/P06_IMPORTS_30I.md",
    "2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660"
  ],
  "1264": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_IMPORTS_30I.txt",
    "9469cc0347ee3a3470ccaaa384d39c7d23acb067db5e09b1275a2a620c03b6a0"
  ]
}
SLOTS = {'01_s06_f3': (20261006,1181,1182), '03_s07_f3': (20261007,1183,1184)}
DOCS = {'deployment':1261,'imports':1263}


def require(v, why):
    if not v:
        raise ValueError(why)


def sha(b):
    require(type(b) is bytes, 'bytes')
    return hashlib.sha256(b).hexdigest()


def encode(obj):
    return (json.dumps(obj,sort_keys=True,ensure_ascii=False,allow_nan=False,
                       separators=(',',':'))+'\n').encode('utf-8')


def ref(i):
    name,pin=PINS[str(i)]
    return dict(file=name,sha256=pin)


def read(fetch,i):
    file=ref(i)
    b=fetch(file['file'])
    require(sha(b)==file['sha256'], 'C'+str(i))
    return b


def draft(step,fetch):
    """Returns pending reference bytes, the two raw documents and a custody map."""
    seed,draft_id,dep_id=SLOTS[step]
    d=json.loads(read(fetch,draft_id))
    dep=read(fetch,dep_id)
    scope=dict(step=step,seed=seed,purpose='minimum_usability_gate')
    require(d['scope']==scope and d['history']=='UNVERIFIED' and
            dep==encode({k:d[k] for k in ('scope','runtime','alias','native')}),'bundle')
    bind=sha(dep)
    require(d['deployment']==bind and d['imports']==dict(binding=bind,
            scope='SOFTWARE_ONLY_NO_DATA',reviewed_before_entry=None),'original review')
    require(d['peer']=={'host':None,'versions':dict.fromkeys(('python','numpy','h5py'))}
            and d['documents']['wayformer'] is None,'original peer')
    docs={}
    links={}
    for role,i in DOCS.items():
        receipt=read(fetch,i+1).decode('utf-8-sig').splitlines()
        b=read(fetch,i)
        prefix='draft sha256 after fill: '
        require(receipt[-1]=='RESULT: PASS' and
                [l for l in receipt if l.startswith(prefix)]==[prefix+sha(b)],'receipt')
        lines=b.decode('utf-8-sig').splitlines()
        require(str(seed)[-2:]+' 的 binding 为 '+bind+'。' in lines[4] and
                step in lines[4] and d['documents'][role] is None,'seed on '+role)
        if role=='imports':
            require('imports.reviewed_before_entry 取真' in lines[5] and
                    'SOFTWARE_ONLY_NO_DATA' in lines[5],'scope of review')
        docs[role]=b
        links['custody/'+role+'.doc']=ref(i)
        d['documents'][role]=sha(b)
    d['imports']['reviewed_before_entry']=True
    return encode(d),docs,links


def six_delta(fetch):
    """Keep the already submitted application byte-for-byte. Return only an overlay."""
    original=json.loads(read(fetch,1235))
    b,docs,links=draft('01_s06_f3',fetch)
    data=json.loads(b)
    require(original['scope']==data['scope'] and original['authorization'] is False
            and original['runtime_source']==ref(1182) and original['reference_draft']==ref(1181)
            and all(original['software'][k] is None for k in links),'application')
    patch=dict(step='01_s06_f3',apply_to=ref(1235),software_delta=links,
               reviewed_binding=data['deployment'],pending_reference_sha256=sha(b),
               reviewed_before_entry=True,authorization=False,
               pending=['custody/wayformer.doc','custody/site.json'])
    return patch,b,docs


def complete(step,fetch,*,wayformer_doc,wayformer_pin,peer,reviewed_reference_pin):
    """Only for the original holder. Both pins are independent reviewer inputs.
    The document-to-peer reading remains a reviewer responsibility. No defaults.
    """
    raw,docs,_=draft(step,fetch)
    require(sha(wayformer_doc)==wayformer_pin and wayformer_doc.strip(),'Wayformer original')
    d=json.loads(raw)
    require(set(peer)=={'host','versions'} and set(peer['versions'])==set(d['runtime']['versions'])
            and all(type(x) is str and x.strip() for x in (peer['host'],*peer['versions'].values())),
            'peer fields')
    d['documents']['wayformer']=wayformer_pin
    d['peer']=peer
    result=encode(d)
    require(sha(result)==reviewed_reference_pin,'independent reference')
    return result,dict(docs,wayformer=wayformer_doc)
