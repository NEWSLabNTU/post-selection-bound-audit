"""Finalize local evidence and hashes; never executes adapters or server commands."""
import datetime
import json
import sys
import traceback
from pathlib import Path
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent;R=O.parent;D=O/'delivery_final'
OLD=R/'task_D_batch6_recovery_glue_v0_3'
W=Path(r'D:\Codex\2026-10-23\task-5\glue_v04_local_suite')
sys.path.insert(0,str(O/'code'))
from bound_io import binding,load_bound,read_bound,sha,write_new
import production_cli as cli
import recovery_glue as recovery

def put(p,x):write_new(p,x);return binding(p)

def main():
    p=load_bound(binding(D/'MACHINE_PLAN_CANDIDATE.json'))
    source=load_bound(p['formal_plan']);loc=p['relocations']
    ar=cli.csv_rows(read_bound(source['a_list'],loc))
    dr=cli.csv_rows(read_bound(source['fixed_dispatch'],loc))
    by={}
    for row in dr:by.setdefault(row['batch_id'],[]).append(cli.key(row))
    try:
        recovery.validate_inputs(p,source,by,ar)
        actual={'status':'PASS_LOCAL_INPUT_VALIDATOR_ONLY','function':'recovery_glue.validate_inputs',
          'source_code':binding(O/'code/recovery_glue.py'),'plan':binding(D/'MACHINE_PLAN_CANDIDATE.json'),
          'A_anchors':len(ar),'remaining_runtime_anchors':sum(len(by[b]) for b in recovery.BATCHES[6:]),
          'server_or_DB_access':False,'full_production_cli_validation':'NOT_RUN_CANDIDATE_NULL_OUTPUT_NO_APPROVAL'}
    except BaseException:
        actual={'status':'FAILED_LOCAL_INPUT_VALIDATOR','traceback':traceback.format_exc()}
    put(D/'ACTUAL_INPUT_VALIDATOR_RESULT.json',actual)
    copies=[]
    for sub in ('code','tests'):
        for f in sorted((O/sub).glob('*.py')):
            q=W/sub/f.name
            copies.append({'file':str(f.relative_to(O)),'delivery':binding(f),'executed_copy':binding(q),
                           'match':sha(f)==sha(q)})
    assert all(x['match'] for x in copies)
    put(D/'EXECUTED_COPY_BINDING.json',{'run_root':str(W),'no_space_copy':True,
      'production_launcher_changed':False,'files':copies})
    tests=[]
    for name,expected in (('legacy_actual_cli',9),('original_27',27),('regular_14',14)):
        f=O/'test_results'/name/'RESULT.json';doc=load_bound(binding(f))
        n=doc.get('matched',sum(x.get('pass',False) for x in doc['cases']))
        assert n==expected and len(doc['cases'])==expected
        tests.append({'suite':name,'matched':n,'total':expected,'result':binding(f),
                      'scope':'LOCAL_ACTUAL_CLI_SYNTHETIC_EXTERNAL_RPC_SDK_H5'})
    put(D/'TEST_EVIDENCE_INDEX.json',tests)
    originals=[]
    for x in load_bound(binding(D/'ORIGINAL_FILES_UNCHANGED.json')):
        originals.append({'path':x['path'],'expected':x['sha256'],'actual':sha(x['path']),
                          'match':sha(x['path'])==x['sha256']})
    evidence=load_bound(binding(D/'EVIDENCE_BINDING_TABLE.json'))
    for x in evidence:
        b=x['local_binding'];actualsha=sha(b['path'])
        originals.append({'path':b['path'],'expected':b['sha256'],'actual':actualsha,'match':actualsha==b['sha256']})
    prior=load_bound(binding(OLD/'delivery/SOURCE_AND_ORIGINAL_VERIFICATION.json'))
    for name in ('C','E'):
        for x in prior[name]:
            actualsha=sha(x['path']);originals.append({'path':x['path'],'expected':x['expected'],
               'actual':actualsha,'match':actualsha==x['expected'],'source':name})
    assert all(x['match'] for x in originals)
    put(D/'FINAL_ORIGINAL_AND_DEPENDENCY_REVERIFY.json',{'files':originals,'all_match':True})
    missing=load_bound(binding(D/'MISSING_ITEMS.json'))
    for item in missing['items']:
        if item['id']=='B01':
            for k in ('action_taken','required_fields'):item.pop(k,None)
            item['note']='14 local tables now bound; actual local input validator checks A fields/order/digest, no DB requery.'
        if item['id']=='B02':
            item['required_accepted_fields_applies_to']='batch0002..0005 only; explicit legacy batch1 schema is separate'
            item.pop('source_lines',None)
        if item['id']=='T01':
            item['note']='This v04 CLI positive runs D validation and real C index resolver/E request adapter; RPC/SDK/H5 execution remains stubbed. Native recovery full-chain not run.'
    put(D/'MISSING_ITEMS_FINAL.json',missing)
    first=load_bound(p['recovery_contract']['completed_batch_evidence'][recovery.BATCHES[0]])
    report={'status':'LOCAL_EVIDENCE_WIRING_AND_SPECIFIED_REGRESSIONS_COMPLETE',
      'production_decision':'NOT_MADE','production_authorized':False,
      'candidate':binding(D/'MACHINE_PLAN_CANDIDATE.json'),'pending':binding(D/'PENDING_APPROVAL.json'),
      'legacy_kind':first['evidence_kind'],'batch1_historical_accepted_receipt_created':False,
      'tests':tests,'actual_input_validation':binding(D/'ACTUAL_INPUT_VALIDATOR_RESULT.json'),
      'runtime':{'tables':14,'anchors':49751,'recordings':436},
      'assembly_initial_failure':{'exit_code':1,'reason':'1419 artifact records include 1416 scenes and 3 metadata; initial assertion treated all as scenes',
        'retained_output':'delivery/','resolution':'Exact existing index structure checked; final output separate delivery_final/'},
      'originals_unchanged':binding(D/'FINAL_ORIGINAL_AND_DEPENDENCY_REVERIFY.json'),
      'remaining_items':binding(D/'MISSING_ITEMS_FINAL.json'),
      'next_linux_facts':binding(O/'NEXT_LINUX_INPUTS_FACTS.md')}
    rb=put(D/'REPORT.json',report)
    text='''# v0.4 本机接线结果

已完成：首批显式 legacy_first_batch_corrected_reuse 证据索引；第2–5批原标准索引；14批runtime绑定。没有创建原首批ACCEPTED_BATCH/PASS。

测试：新增真实CLI证据链9/9、原恢复27/27、原常规14/14。直接读取实际五批证据通过；本机完整恢复输入验证函数结果见ACTUAL_INPUT_VALIDATOR_RESULT.json。以上不代表完整生产CLI/原生SDK/H5/服务器状态通过。

实测入口位置为无空格本机副本，交付/执行源码SHA一致。RPC、SDK、H5外部动作仍用明确桩；正例实际调用序列index6→gate6→dispatch7各一次。负例均在预期位置拒绝，无后续派发或重试。第2–5原比较条件不变，仅以SHA定位本机同字节副本；C/E源文件未改。

原索引含1416场景和3元数据。第一次组装断言错误已保留在delivery，修正后完整新输出在delivery_final；无原证据覆盖。读取1416索引场景记录及冻结1416身份、原闭合checks，不重读场景/H5。

候选仍不可部署执行：run_id占位、output_namespace=null、production registry及213风险接受未取得、真实Linux恢复接合未执行；当前批准全部false。旧生产HELD未处理。顺序对正式预处理影响仍不作一致性结论。

完整原始输入/输出/调用trace位于test_results；完整SHA见根FILES_SHA256.json。仅交付事实，不作生产放行判断。
'''
    (D/'REPORT.md').write_text(text,encoding='utf-8')
    cmd='''NOT EXECUTABLE — candidate only, no production approval.
Future syntax (placeholders must be explicitly resolved and frozen):
<D-controller-python> -B <deployed-D>/production_cli.py run --plan <final-plan> --plan-sha256 <final-plan-SHA> --approval <external-approval> --approval-sha256 <approval-SHA>
No deploy/root/run identity or valid approval was generated. Pending approved=false.
'''
    (D/'START_COMMAND_CANDIDATE.txt').write_text(cmd,encoding='utf-8')
    handoff={'status':report['status'],'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
      'report':rb,'report_markdown':binding(D/'REPORT.md'),'candidate':report['candidate'],
      'pending':report['pending'],'recovery_glue':binding(O/'code/recovery_glue.py'),
      'legacy_verifier':binding(O/'code/legacy_first_batch.py'),'controller':binding(O/'code/production_cli.py'),
      'test_evidence':binding(D/'TEST_EVIDENCE_INDEX.json'),'remaining_items':report['remaining_items'],
      'production_authorized':False,'server_operations':0,'source_registry_created':False,'risk_213_accepted':False}
    hb=put(O/'HANDOFF.json',handoff)
    files=[{'relative_path':str(f.relative_to(O)).replace('\\','/'),'bytes':f.stat().st_size,
            'sha256':sha(f)} for f in sorted(O.rglob('*')) if f.is_file() and f.name!='FILES_SHA256.json']
    manifest=put(O/'FILES_SHA256.json',{'schema':'task-d-delivery-sha256-v1','files':files,
      'self_excluded':True,'file_count':len(files)})
    assert all(sha(O/x['relative_path'])==x['sha256'] for x in files)
    print(json.dumps({'handoff':hb,'manifest':manifest,'candidate':report['candidate'],
      'actual_input_validation':actual,'test_totals':[x['matched'] for x in tests],'files':len(files)}))

if __name__=='__main__':main()
