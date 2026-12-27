"""PC-only reader linkage. No launch, approvals, data readers or environment inference.

Research 11 successor (2026-12-22) of cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_t1_pc/bind_pc.py
(0d7dcbbf...).  Owner 12-22: the T1 entry must carry the p01 identity, and T1 swaps to the same speed-up reader as
the S5 p01 positive control.  Changed, and only these: CODE (the p01 package, the bytes deployed on 241), READER
(a7f7d951..., 65 entries), package size 102, MATCH (p01 attempt, p01 grant digest as context, p01 package), RECEIVER
and its path (l241/receipt_p01.py), and the expected delta against the first T1 tree in index().  Every check of
fields() and compare() is otherwise the original.

Version r2 (ndp_t1/r2): the T1 entry hashes the reader as compact JSON plus a newline (entry30.version,
training30.bind).  The p01 package's code.json holds the same 65 names and digests but was written without the final
newline (file a7f7d951..., compact form bda06337...).  So READER is now the compact identity bda06337..., as in the
other three T1 modules, and fields() checks the package's code.json bytes against CODE_JSON and then requires its
compact form to give READER.  This is the only check added; v1 (ndp_t1/bind_pc.py) is superseded.
"""
import ast
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
PC = T5 / 'cl1330_keyan10/ndp'
PORT = T5 / 'cl1329_keyan11/ndp_s5_port'
CODE = PORT / 'nl04/code'
RECEIPT = PORT / 'l241/receipt_p01.py'
ENTRY = 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main/'
DEV35 = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/'
OLD = T5 / 'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp'
SEEDS = ('20261006','20261007','20261008')
FIXED = '8750f7071b1dbddc299d616dc475901a30ff98cfe430d8df93f3596652b6a76b'
SOURCE = '3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36'
READER = 'bda06337ac494eb15a91ac16c0151ddd5f5974cc058bdc8e159d6d2bc6ef1dd2'
CODE_JSON = 'a7f7d9516b62c278edbd3c3bbadf3d8f9e245c10b950d9508fb8e43a234715f1'
ORIGINAL = '23210de000a5dabf954384ebd25c8a03ce56a7ff052ec3a75f26770792c111c0'
RECEIVER = '943b62d99f20db8627422a132595fd0c9908701560bb26cded5ced88278cb2fa'
MATCH = dict(attempt='E9-S5-125705-p01',
             context='8e4d6043b68000b2d742c8055b9a6189373711e3fe3fd0a5a4c1b6239075a9ac',
             package='4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952')
CHANGED = sorted(['cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py',
                  ENTRY+'adapter_r3.py', ENTRY+'main.py', DEV35+'cl298/cl240_core.py', DEV35+'womdr/draws.py',
                  DEV35+'womdr/projection_bindings.py'])
ADDED = {ENTRY+'fixed_history_pc.py', DEV35+'cl298/menu28.c', DEV35+'cl298/menu28.so'}
PC_ONLY = {'DELEGATED_S5_PC.txt':'14540580eb3085a9bfb8441d63a6933a43ea12aff002374b24849fb134f875da',
           'DELEGATED_S5_BINDING.txt':'2ea9d07972ea69f6fc727c489a6b3b3ce2bc63f7bf51df392cfbfdd6ba2320c6'}
EXTERNAL = ('source','clearance','positive_control','fixed_decision_sha256',
            'numeric_inventory_sha256','inventory_review_sha256')

def need(v, why):
    if not v: raise ValueError(why)

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def check(path, pin):
    raw = path.read_bytes()
    need(digest(raw)==pin, path.name)
    return raw

def fields():
    # Only existing PC code, receipt identities and support references. Never dereference a data path.
    files=json.loads(check(CODE/'FILES.json',MATCH['package']))
    code=json.loads(check(CODE/'code.json',CODE_JSON))
    need(digest(json.dumps(code,sort_keys=True,separators=(',',':')).encode()+b'\n')==READER,'reader identity')
    src=json.loads(check(CODE/'s5_source_pins.json',SOURCE))
    fixed=json.loads(check(PC.parent/'records/fixed_output_scope.json',FIXED))
    need(src['model']==fixed['model']=='NDPNet' and src['scope']==fixed['source_scope']=='E9','scope')
    need(fixed['T1'] is fixed['V'] is fixed['authorization'] is False,'history only')
    need(set(src['training_status'].values())=={'pending_control'},'control provenance')
    need(len(code)==65 and len(files)==102,'size')
    for name,h in code.items():
        need(files['tree/'+name]==h,'reader membership')
        check(CODE/'tree'/name,h)
    entry=CODE/'tree'/ENTRY
    assignments={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse((entry/'parent30.py').read_bytes()).body
                 if isinstance(n,ast.Assign) and n.targets[0].id in ('INPUTS','REF_SHA')}
    refs=json.loads(check(entry/'ledger_refs.json',assignments['REF_SHA']))
    need(refs==src['ledgers'] and set(refs)==set(SEEDS),'three readbacks')
    need(src['support']==assignments['INPUTS'] and all(src['support'][k]==v for k,v in fixed['matched_support'].items()),'support')
    need(files['tree/'+ENTRY+'train_refs.json']==src['support']['train_sha'],'training reference only')
    env={}
    for row in fixed['history']:
        s=row['seed']
        ref=refs[s]
        need(row['ledger']==ref and len(ref)==7 and 'calibration' not in ref,'source')
        need(row['producer_build']==row['effective_precision']=='unknown','unknown history')
        need(row['producer_record_verified'] is row['paired_environment_resolved'] is False,'history facts')
        env[s]={k:row[k] for k in ('original_sha256','generation_receipt_sha256','adapter_sha256',
                                 'producer_record_verified','paired_environment_resolved')}
        env[s].update(build='unknown',precision='unknown',checkpoint=ref['checkpoint'],payload=ref['payload'])
    need(tuple(env)==SEEDS,'order')
    return dict(src['support'],model='NDPNet',scope='T1',fixed_output=FIXED,code=code,ledgers=refs),env

def compare(expected,env,cfg,evidence,projection,reviewed):
    """Pure comparison for the original custodian. reviewed is supplied from outside,
    never inferred from receipt_p01.project. Does not certify, sign, reserve or call T1."""
    need(all(cfg[k]==v for k,v in expected.items()),'reader/source drift')
    need(set(cfg['training_status'])==set(SEEDS) and
         set(cfg['training_status'].values())<={'available','pending_absent','pending_invalid'},'T1 training')
    need(all(projection[k]==v for k,v in MATCH.items()),'wrong control')
    need(projection['release'] is projection['certified'] is projection['zero_proven'] is False,'raw projection')
    need(len(projection['rows'])==107 and len(projection['events'])==24,'scope')
    for k in ('closed','restricted'):
        need(re.fullmatch('[0-9a-f]{64}',projection[k]) and reviewed[k]==projection[k],'wrong S5 receipt')
    for k in EXTERNAL:
        need(re.fullmatch('[0-9a-f]{64}',cfg[k]) and reviewed[k]==cfg[k],'external field '+k)
    need(evidence['k6_receipt']==cfg['positive_control'] and evidence['method']=='S5','independent acceptance')
    need(evidence['reader']==cfg['code'] and evidence['ledger_refs']==cfg['ledgers'],'identity')
    need(evidence['fixed_output']==FIXED and digest(evidence['fixed_output_bytes'])==FIXED,'fixed archive')
    need(set(evidence['environment'])==set(env),'history scope')
    for s,record in env.items():
        supplied=evidence['environment'][s]
        for k,v in record.items():
            need(type(supplied[k]) is type(v) and supplied[k]==v,'altered history')
    # This checks only the link. parent30.bind and main.execute retain ALL original checks.

def index():
    expected,env=fields()
    for name,h in PC_ONLY.items(): check(PC/name,h)
    check(RECEIPT,RECEIVER)
    old=json.loads(check(OLD/'code.json',ORIGINAL))
    code=expected['code']
    changed=sorted(k for k in old if code[k]!=old[k])
    need(changed==CHANGED and set(code)-set(old)==ADDED,'delta')
    def functions(raw):
        return {n.name:ast.dump(n) for n in ast.parse(raw).body if isinstance(n,ast.FunctionDef)}
    m=ENTRY+'main.py'
    a=functions(check(OLD/'tree'/m,old[m]))
    b=functions(check(CODE/'tree'/m,code[m]))
    need(set(a)==set(b) and {k for k in a if a[k]!=b[k]}=={'bind','code'},'main delta')
    need({'scoring','joint','execute'}<=set(a),'reader')
    return dict(authority=False,review_only=True,branch='fixed outputs within seed, ledger and window only',
                code_path=CODE.relative_to(T5).as_posix()+'/tree',reader_manifest=READER,baseline=ORIGINAL,
                identical=len(old)-len(changed),changed=changed,added=sorted(ADDED),source_pins=SOURCE,
                ledgers=digest((CODE/'tree'/ENTRY/'ledger_refs.json').read_bytes()),
                support=expected['order_sha'],fixed_output=FIXED,history=env,preparation=PC_ONLY,
                control_identity=MATCH,control_receiver=RECEIVER,required_external_fields=list(EXTERNAL),
                training_status=None,training_profile=None,scientific_acceptance=None,
                restrictions=['producer build and effective precision unknown','06 adapter differs from 07/08',
                              'ten-window replay agrees internally; historical Top-1 differences 3/7 retained',
                              'no cross-environment pair, noise, V, E8 or training inference'])
