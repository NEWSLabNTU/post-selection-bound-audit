"""Retained real-CLI tests: local full D2 plus a real-writer synthetic D1."""
import argparse
import copy
import hashlib
import importlib.util
import json
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BATCH = HERE.parent
OLD = BATCH/'POST_20261102_K_READ_TOOLS_V1'
PREP = BATCH/'POST_20261102_K_PREP_TOOLS_V1'
EXEC = BATCH/'POST_20261102_K_READ1_EXEC_PREP_V1'
TOOLS = HERE.parents[3]/'tools'
ROOT = BATCH/'test-evidence/KG1_20261103_A2'
LIMITS = {'max_seconds': 600, 'max_input_bytes': 512 << 20, 'max_parents': 512,
          'max_rows': 2_000_000, 'max_output_bytes': 512 << 20}
REKEY = HERE/'formal_anchor_grid_rekey_v1.py'
BUILDER = HERE/'formal_lidar_proxy_build_v2.py'
BRIDGE = HERE/'formal_anchor_inventory_assemble_v4.py'
V1 = PREP/'formal_anchor_inventory_assemble_v1.py'
CHECKER = EXEC/'verify_read1_d2_certificate_v2.py'
COMMANDS = []


def sha(value):
    return hashlib.sha256(value.read_bytes() if isinstance(value, Path) else value).hexdigest()


def canon(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False, separators=(',', ':')).encode()


def pin(path):
    return {'path': str(path.resolve()), 'sha256': sha(path)}


def put(path, value):
    path.write_bytes(canon(value))
    return path


def invoke(tool, args, label, expected=0):
    number = len(COMMANDS)+1
    argv = [sys.executable, '-I', '-B', str(tool), *args]
    began = time.monotonic()
    result = subprocess.run(argv, capture_output=True, timeout=650)
    output = ROOT/'commands'/('%02d_%s.json' % (number, label))
    output.write_bytes(result.stdout)
    error = output.with_suffix('.stderr')
    error.write_bytes(result.stderr)
    row = {'label': label, 'argv': argv, 'tool_sha256': sha(tool), 'expected_exit': expected,
           'actual_exit': result.returncode, 'seconds': time.monotonic()-began,
           'stdout': pin(output), 'stderr': pin(error)}
    COMMANDS.append(row)
    (ROOT/'commands.json').write_bytes(canon(COMMANDS))
    assert result.returncode == expected, (label, result.returncode, result.stderr.decode(errors='replace'))
    if expected == 2:
        assert result.stdout == b'', label+' emitted partial stdout'
    else:
        assert result.stderr == b'', label+' emitted stderr'
    return output


def cli(tool, spec, label, expected=0):
    path = put(ROOT/'actions'/(label+'.json'), spec)
    return invoke(tool, ['--spec', str(path), '--spec-sha256', sha(path)], label, expected)


def rekey_spec(kind, source, acceptance, certificate, label):
    return {'schema': 'skillformer_anchor_grid_rekey_action_v1', 'contract_id': 'SF-OBS-BOUNDARY-20261026-v1',
            'action_id': label, 'kind': kind, 'roles': ['D0','V0'], 'input_source': pin(source),
            'mapping_acceptance': pin(acceptance), 'timeline_certificate': pin(certificate),
            'assembler_v1': pin(V1), 'limits': LIMITS}


def build_spec(rekeyed, cert, cert_action, label):
    return {'schema': 'skillformer_lidar_proxy_build_action_v2', 'contract_id': 'SF-OBS-BOUNDARY-20261026-v1',
            'action_id': label, 'roles': ['D0','V0'], 'rekeyed_d2': pin(rekeyed),
            'timeline_certificate': pin(cert), 'certificate_action': pin(cert_action),
            'certificate_tool': pin(PREP/'formal_anchor_timeline_certificate_v1.py'),
            'assembler_v1': pin(V1), 'limits': LIMITS}


def assemble_spec(source, cert, rule, label, v1=False):
    return {'schema': 'skillformer_anchor_inventory_assemble_action_v1' if v1 else 'skillformer_anchor_inventory_assemble_action_v4',
            'contract_id': 'SF-OBS-BOUNDARY-20261026-v1', 'action_id': label,
            'rule': rule, 'roles': ['D0','V0'], 'normalized_source': pin(source),
            'timeline_certificate': pin(cert), 'limits': LIMITS,
            **({} if v1 else {'assembler_v1': pin(V1)})}


def assemble_both(source, cert, rule, label):
    bridged = cli(BRIDGE, assemble_spec(source, cert, rule, label), label+'_bridge')
    # Persist the exact compatibility view used internally by the reviewed bridge;
    # original provenance remains in source and bridge action, never relabelled.
    src = json.loads(source.read_bytes())
    if rule == 'FULL_TIME_RULE':
        shadow = {'schema': 'skillformer_anchor_inventory_normalized_source_v1',
                  'contract_id': 'SF-OBS-BOUNDARY-20261026-v1', 'rule': rule,
                  'roles': src['roles'], 'parents': src['parents'], 'rows': src['rows']}
    else:
        shadow = {k:v for k,v in src.items() if k not in ('grid_rekey','builder_tool_sha256')}
    shadow.update(source_mode='SYNTHETIC_OR_PRENORMALIZED_METADATA_ONLY',
                  server_file_read=False, array_read=False, exclusion_file_read=False)
    compatible = put(ROOT/(label+'_v1_view.json'), shadow)
    assembled = cli(V1, assemble_spec(compatible, cert, rule, label, v1=True), label+'_v1_cli')
    assert assembled.read_bytes() == bridged.read_bytes()
    return bridged


def checker(report, spec, certificate, label):
    return invoke(CHECKER, ['--report',str(report),'--report-sha256',sha(report),
        '--spec',str(spec),'--spec-sha256',sha(spec), '--certificate',str(certificate),
        '--certificate-sha256',sha(certificate)], label)


def synthetic_fixture():
    sys.path.insert(0,str(OLD))
    fixture_path = OLD/'test_k_read_tools_v2.py'
    loader = importlib.util.spec_from_file_location('old_real_writer_fixture',fixture_path)
    fx = importlib.util.module_from_spec(loader)
    loader.loader.exec_module(fx)
    original_make_db = fx.make_db
    offsets = {fx.PARENTS['D0']: 49926, fx.PARENTS['V0']: 50019}
    def make_offset_db(path,parent):
        original_make_db(path,parent)
        con = sqlite3.connect(path)
        con.execute('UPDATE ego_pose SET timestamp=timestamp+?',(offsets[parent],))
        con.execute('UPDATE lidar_pc SET timestamp=timestamp+?',(offsets[parent],))
        con.commit();con.close()
    fx.make_db = make_offset_db  # fixture generation only; no production substitution
    fx.run_entry = lambda tool,spec_path,expected=0: type('Result',(),{'stdout': invoke(tool,
        ['--spec',str(spec_path.resolve()),'--spec-sha256',sha(spec_path)],
        'fixture_'+tool.stem+'_'+str(len(COMMANDS)),expected).read_bytes()})()
    class OffsetFixture(fx.Fixture):
        def make_store(self,role,parent):
            role_dir=self.root/('s'+role)/role
            (role_dir/'inputs').mkdir(parents=True)
            (role_dir/'exclusions').mkdir()
            arrays=fx.store.empty(fx.store.INPUT_SPEC,1)
            anchor=3_000_000+offsets[parent]
            arrays['record_id'][0]=sha(fx.boundary.canonical({'parent_log':parent,'anchor_timestamp_us':anchor}))
            arrays['anchor_timestamp_us'][0]=anchor
            arrays['anchor_pose_timestamp_us'][0]=anchor
            arrays['agent_count'][0]=1
            files=fx.store.write_group(role_dir/'inputs'/parent,arrays,'inputs')
            ex=fx.boundary.canonical({'parent_log':parent,'exclusions':[{'parent_log':parent,
                'grid_timestamp_us':8_000_000+offsets[parent],'reason':'missing_future_grid'}],
                'A_future_validity':'NOT_APPLICABLE'})
            expath=role_dir/'exclusions'/(parent+'.json');expath.write_bytes(ex)
            common={'freeze_sha256':'1'*64,'control_sha256':{'freeze':'1'*64,'parents':'2'*64,
                'contract':'3'*64,'policy':'4'*64,'request':'5'*64},'sampling_rule':'nearest_grid_v3',
                'code_sha256':{'formal_data_extract_v5.py':'6'*64},'store':'per_parent_npy_v5',
                'future_validity':'D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED','numpy_version':fx.np.__version__,
                'processor_mapping':'synthetic-real-writer','map_scope':'synthetic-real-writer',
                'target_validity_source':'synthetic-real-writer','actual_pose_nonoverlap':'synthetic-real-writer'}
            manifest=fx.store.manifest_bytes('inputs',role,common,[{'parent_log':parent,'records':1,
                'files':files,'exclusions_sha256':sha(ex)}])
            manifest_path=role_dir/'inputs_manifest.json';manifest_path.write_bytes(manifest)
            artifacts=[]
            for name in sorted(files):
                p=role_dir/'inputs'/parent/(name+'.npy')
                artifacts.append({'path':str(p),'size_bytes':p.stat().st_size,'content_sha256_from_manifest':files[name]})
            receipt={'schema':'skillformer_parent_engineering_receipt_v2','contract_id':'SF-OBS-BOUNDARY-20261026-v1',
                'status':'ENGINEERING_ACCEPTED','role':role,'parent_log':parent,'numeric_arrays_read_by_receipt':False,
                'role_output_dir':str(role_dir),'records':1,'exclusion_count':1,
                'manifests':{'inputs':pin(manifest_path)},'exclusions':{**pin(expath),'count':1,'size_bytes':len(ex)},
                'numeric_artifacts':artifacts}
            receipt_path=self.root/('r'+role+'.json');receipt_path.write_bytes(fx.boundary.canonical(receipt))
            return {'role':role,'parent_log':parent,**pin(receipt_path)}
    location=ROOT/'fx';location.mkdir()
    fixture=OffsetFixture(location)
    cert=fixture.certificate()
    accepted=checker(fixture.d2_path,fixture.db_spec,cert,'synthetic_checker')
    adapted=cli(OLD/'formal_d1_identity_exclusion_adapter_v1.py',json.loads(fixture.adapter_spec.read_bytes()),'synthetic_real_d1')
    return fixture,cert,accepted,adapted


def main():
    ROOT.mkdir(parents=True)  # exclusive evidence attempt, never overwrite prior run
    (ROOT/'commands').mkdir();(ROOT/'actions').mkdir()
    policy=HERE.parents[3]/'config/execution_policy.json'
    policy_before=sha(policy)
    report=BATCH/'KR1/k_read1_fv2rd/ATTEMPT1/report.json'
    acceptance=report.with_name('D2_CERTIFICATE_ACCEPTANCE.json')
    cert=EXEC/'FULL_V2/full_v2_certificate.json'
    assert sha(report)=='c567cc90bff134d6341b33a0eff53719c9286a5e8c02cc44cc028d41279d01a5'
    assert sha(acceptance)=='a13a942fca7c7108e9208e8a373dba5fbf4c97d567b02f96924669067466d3a6'
    assert sha(cert)=='ab4916bd9c8c79dd5bccf4dd4715e6978b9aeea550ce0c12b8087854466176cd'
    assert sha(V1)=='7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b'
    input_sha={str(p):sha(p) for p in (report,acceptance,cert,V1)}
    full_spec=rekey_spec('D2',report,acceptance,cert,'real_full_d2')
    rekeyed=cli(REKEY,full_spec,'real_full_rekey')
    proxy=cli(BUILDER,build_spec(rekeyed,cert,EXEC/'FULL_V2/full_v2_certificate_action.json','real_full_proxy'),'real_full_proxy')
    inventory=assemble_both(proxy,cert,'LIDAR_PROXY','real_full')
    inv=json.loads(inventory.read_bytes())
    assert len(inv['parents'])==307 and len(inv['rows'])==167476
    original=json.loads(report.read_bytes())['d2_anchor_rows'];changed=json.loads(rekeyed.read_bytes())['rows']
    assert [x['anchor_timestamp_us'] for x in original]==[x['anchor_timestamp_us'] for x in changed]
    fx,scert,saccept,d1=synthetic_fixture()
    d1spec=rekey_spec('D1',d1,saccept,scert,'synthetic_d1_rekey')
    sd1=cli(REKEY,d1spec,'synthetic_d1_rekey')
    full=assemble_both(sd1,scert,'FULL_TIME_RULE','synthetic_full')
    d2spec=rekey_spec('D2',fx.d2_path,saccept,scert,'synthetic_d2_rekey')
    sd2=cli(REKEY,d2spec,'synthetic_d2_rekey')
    sp=cli(BUILDER,build_spec(sd2,scert,fx.cert_action,'synthetic_proxy'),'synthetic_proxy')
    pi=assemble_both(sp,scert,'LIDAR_PROXY','synthetic_proxy')
    before=json.loads(d1.read_bytes())['rows'];after=json.loads(sd1.read_bytes())['rows']
    for a,b in zip(before,after):
        assert {k:v for k,v in a.items() if k!='grid_timestamp_us'}=={k:v for k,v in b.items() if k!='grid_timestamp_us'}
        assert a['grid_timestamp_us']-b['grid_timestamp_us'] in (49926,50019)
    for label,mutation in [('mapping_not_bijective',lambda a:a['mapping_records'].__setitem__(1,copy.deepcopy(a['mapping_records'][0]))),
                           ('acceptance_not_match',lambda a:a.update(status='D2_GRID_MISMATCH_REQUIRES_USER'))]:
        a=json.loads(saccept.read_bytes());mutation(a)
        path=ROOT/(label+'.json');path.write_bytes(canon(a)+b'\n')
        bad=copy.deepcopy(d2spec);bad['mapping_acceptance']=pin(path)
        cli(REKEY,bad,label,2)
    for label,mutate in [('input_anchor_changed',lambda a:a['d2_anchor_rows'][0].update(anchor_timestamp_us=1)),
                          ('input_row_missing',lambda a:a['d2_anchor_rows'].pop()),
                          ('input_row_extra',lambda a:a['d2_anchor_rows'].append(copy.deepcopy(a['d2_anchor_rows'][0])))]:
        a=json.loads(fx.d2_path.read_bytes());mutate(a);path=put(ROOT/(label+'.json'),a)
        bad=copy.deepcopy(d2spec);bad['input_source']=pin(path);cli(REKEY,bad,label,2)
    forged=json.loads(sd2.read_bytes());forged['rows'][0]['anchor_timestamp_us']+=1
    path=put(ROOT/'changed_rekey_d2.json',forged)
    cli(BUILDER,build_spec(path,scert,fx.cert_action,'changed_rekey'),'builder_changed_row',2)
    forged=json.loads(sd1.read_bytes());forged['rows'][0].update(eligible=False,reason='missing_future_grid')
    path=put(ROOT/'changed_rekey_d1.json',forged)
    cli(BRIDGE,assemble_spec(path,scert,'FULL_TIME_RULE','changed_d1'),'bridge_changed_row',2)
    forged=json.loads(sp.read_bytes());forged['rows'][0].update(eligible=False,reason='missing_future_grid')
    path=put(ROOT/'changed_proxy_decision.json',forged)
    cli(BRIDGE,assemble_spec(path,scert,'LIDAR_PROXY','changed_decision'),'bridge_decision_hash',2)
    forged=json.loads(sp.read_bytes());forged['rows'][0]['anchor_timestamp_us']+=1
    path=put(ROOT/'changed_proxy_anchor.json',forged)
    cli(BRIDGE,assemble_spec(path,scert,'LIDAR_PROXY','changed_anchor'),'bridge_proxy_anchor',2)
    bad=copy.deepcopy(d2spec);bad['limits']=dict(LIMITS,max_rows=3)
    cli(REKEY,bad,'resource_row_limit',2)
    bad=copy.deepcopy(d2spec);bad['input_source']['sha256']='0'*64
    cli(REKEY,bad,'input_sha_fault',2)
    comparator=PREP/'formal_anchor_rule_compare_v2.py'
    cs={'schema':'skillformer_anchor_rule_comparison_action_v2','contract_id':'SF-OBS-BOUNDARY-20261026-v1',
        'action_id':'synthetic-aligned-comparison','roles':['D0','V0'],
        'proxy_inventory':pin(pi),'full_inventory':pin(full),
        'limits':{'max_seconds':30,'max_input_bytes':2<<20,'max_rows':1000,'max_output_bytes':2<<20}}
    comparison=cli(comparator,cs,'synthetic_comparator')
    assert all(sha(Path(p))==s for p,s in input_sha.items())
    assert sha(policy)==policy_before
    summary={'status':'PASS','commands':len(COMMANDS),'positive_commands':sum(x['expected_exit'] in (0,3) for x in COMMANDS),
        'negative_commands':sum(x['expected_exit']==2 for x in COMMANDS),'real_parents':len(inv['parents']),
        'real_grid_rows':len(inv['rows']),'real_null_anchors':sum(x['anchor_timestamp_us'] is None for x in inv['rows']),
        'real_inventory':pin(inventory),'synthetic_full_inventory':pin(full),'synthetic_comparison':pin(comparison),
        'synthetic_offsets_us':[49926,50019],'inputs_before_and_after':input_sha,
        'policy_before_sha256':policy_before,'policy_after_sha256':sha(policy),'server_connection_performed':False,
        'real_array_or_exclusion_read':False,'fixtures_are_synthetic':True}
    (ROOT/'SUMMARY.json').write_bytes(canon(summary))
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--evidence-dir',type=Path,default=ROOT)
    args=parser.parse_args()
    ROOT=args.evidence_dir.resolve()
    main()
