"""Local evidence packaging only. No network, source edits, approval or execution."""
import ast
import copy
import csv
import difflib
import gzip
import hashlib
import json
import shutil
import sys
from pathlib import Path
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent
R=O.parent
P=R/'task_D_production_recovery_approval_candidate_v0_1'
C=R/'task_C_batch6_external_approval_v0_2'
E=R/'task_E_batch6_recovery_approval_v0_1'
D=R/'task_D_v0_46_c1103_final_isolated_acceptance/package/D'
OUT=O/'delivery'

def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
def bind(p):return {'path':str(Path(p).resolve()),'sha256':sha(p)}
def load(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def put(p,x):
    with Path(p).open('x',encoding='utf-8',newline='\n') as f:
        f.write(x if isinstance(x,str) else json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
    return bind(p)
def lines(p,terms):
    return [{'line':i,'text':s} for i,s in enumerate(Path(p).read_text(encoding='utf-8').splitlines(),1)
            if any(t in s for t in terms)]
def sums(root):
    rows=[]
    for line in (root/'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
        if not line.strip():continue
        digest,name=line.split(maxsplit=1);name=name.strip().lstrip('*')
        p=root/name
        rows.append({'path':str(p),'expected':digest,'actual':sha(p),'match':sha(p)==digest})
    assert all(x['match'] for x in rows)
    return rows

OUT.mkdir(exist_ok=False)
(OUT/'diff').mkdir()
verification={'C':sums(C),'E':sums(E)}
assert sha(C/'HANDOFF.json')=='20401bef45415eae9cadbaec3bf19097554c53f36fff998b4be984173b625049'
assert sha(E/'code/external_approval_contract.py')=='e225a9439b8160b5212aa09df56e068a6d575158cc182a85b1cb909b640be304'
old_sources=load(P/'SOURCE_SHA256_MANIFEST.json')['references']
verification['prior_source_inventory']=[]
for b in old_sources:
    if b.get('exists'):
        p=Path(b['path']);item={'path':str(p),'expected':b['sha256'],'actual':sha(p)}
        item['match']=item['actual']==item['expected'];verification['prior_source_inventory'].append(item)
assert all(x['match'] for x in verification['prior_source_inventory'])
verification['D_original_unchanged']=[]
verification['new_D_source']=[]
for p in sorted((O/'code').glob('*.py')):
    ast.parse(p.read_text(encoding='utf-8'),filename=str(p))
    original=D/p.name
    originaltext=original.read_text(encoding='utf-8') if original.exists() else ''
    diff=''.join(difflib.unified_diff(originaltext.splitlines(True),p.read_text(encoding='utf-8').splitlines(True),
                                    fromfile='frozen_D046/'+p.name,tofile='new_glue_v03/'+p.name))
    if diff:put(OUT/'diff'/(p.name+'.diff'),diff)
    verification['new_D_source'].append({**bind(p),'changed_from_D046':not original.exists() or sha(p)!=sha(original)})
    if original.exists():
        before=next(x for x in old_sources if x['path']==str(original))
        verification['D_original_unchanged'].append({**bind(original),'matches_previous_inventory':sha(original)==before['sha256']})
verification['old_glue_versions']={}
for n in ('v0_1','v0_2'):
    folder=R/('task_D_batch6_recovery_glue_'+n)
    verification['old_glue_versions'][n]=[bind(p) for p in sorted(folder.glob('*')) if p.is_file()]
verifybind=put(OUT/'SOURCE_AND_ORIGINAL_VERIFICATION.json',verification)

# Preserve the successful no-space regression outputs verbatim in this deliverable.
regular=Path(r'D:\Codex\2026-10-23\task-5\glue_v03_regular_regression_copy')
checks=[]
for p in sorted((O/'code').glob('*.py')):
    checks.append({'file':p.name,'source_sha256':sha(p),'executed_copy_sha256':sha(regular/'code'/p.name),
                   'match':sha(p)==sha(regular/'code'/p.name)})
assert all(x['match'] for x in checks)
shutil.copytree(regular/'results',O/'test_results/regular_regression02')
put(OUT/'REGULAR_REGRESSION_COPY_BINDING.json',{'source_files':checks,'run_location':str(regular),
    'production_launcher_modified':False,'reason':'Windows os.execv path containing spaces failed; identical source executed in a no-space local copy.'})

sys.path.insert(0,str(E/'code'))
import external_approval_contract as auth
import run_dynamic_autobot_sample as writer
sys.path.insert(0,str(O/'code'))
from bound_io import load_module
sem=load_module(bind(C/'code/reservation_semantics_v1.py'),'delivery_shared_semantics')
frozen=load(P/'FROZEN_BATCH_BINDINGS.json')
formalpath=Path(frozen['formal_plan']['path']);formal=load(formalpath)
assert sha(formalpath)==writer.FORMAL_PLAN_SHA
frozen_by={x['batch_id']:x for x in frozen['batches']}
oldplanpath=R/'task_D_v0_27_production_contract/outputs_final/MACHINE_PLAN_V0_27.json'
plan=load(oldplanpath)
deployment=load(R/'task_D_v0_27_production_contract/outputs_final/DEPLOYMENT_SOURCES_AT_OFFICIAL_ROOT.json')
loc={x['sha256']:x['path'] for x in old_sources if x.get('exists')}
for x in deployment['files']:
    p=Path(x['local_source'])
    if p.is_file() and sha(p)==x['sha256']:loc[x['sha256']]=str(p)
def localize(x):
    if isinstance(x,dict):
        y={k:localize(v) for k,v in x.items()}
        if 'path' in x and 'sha256' in x and x['sha256'] in loc:y['path']=loc[x['sha256']]
        return y
    if isinstance(x,list):return [localize(v) for v in x]
    return x
plan=localize(plan)
plan.update(candidate_only=True,executable=False,approved=False,production_authorized=False,
    approval_status='INCOMPLETE_BINDINGS_NOT_AN_EXECUTABLE_APPROVAL_TARGET',
    continuation_mode=auth.RECOVERY_TAG,run_id='PENDING_UNIQUE_RECOVERY_RUN_ID',
    batch_ids=auth.BATCH_IDS[5:],already_completed_batch_ids=auth.BATCH_IDS[:5],
    formal_plan=bind(formalpath),output_namespace=None,
    controller=bind(O/'code/production_cli.py'),
    controller_support_files=[bind(p) for p in sorted((O/'code').glob('*.py')) if p.name!='production_cli.py'])
plan['authorization']={k:False for k in set(plan['authorization'])|{'index_only_recovery','production','continuation'}}
plan['components']['dispatcher']['entry']=bind(O/'code/c_dispatch_adapter.py')
plan['components']['dispatcher']['support_files']=[bind(p) for p in sorted((O/'code').glob('*.py')) if p.name!='c_dispatch_adapter.py']
plan['native_C']['code_root']=str(C/'code')
plan['native_C']['code_sha256']={p.name:sha(p) for p in sorted((C/'code').glob('*.py'))}
plan['native_E']['entry']=bind(E/'code/run_dynamic_autobot_sample.py')
plan['native_E']['code_sha256']={p.name:sha(p) for p in sorted((E/'code').glob('*.py'))}
plan['native_E']['read_config']=bind(E/'config/autobot_read_config.json')
template=load(R/'task_E/v0_13_external_approval/config/runtime_production.template.json')
template['continuation_mode']=auth.RECOVERY_TAG
plan['native_E']['template']=put(OUT/'NATIVE_E_RECOVERY_TEMPLATE.json',template)
plan['components']['sample_writer']['entry']=plan['native_E']['entry']
plan['components']['sample_writer']['support_files']=[bind(p) for p in sorted((E/'code').glob('*.py')) if p.name!='run_dynamic_autobot_sample.py']
plan['corrected_checker']=bind(E/'code/corrected_target_gate.py')
plan['shared_reservation_function']=bind(C/'code/reservation_semantics_v1.py')
baseline=load(P/'CODE_CONFIG_ENVIRONMENT_BINDINGS.json')
plan['readonly_maps']={k:v for k,v in baseline['conversion']['readonly_maps'].items() if k in ('path','sha256')}
plan['sync_font_discovery']=bind(C/'font_discovery_policy.json') if (C/'font_discovery_policy.json').exists() else bind(R/'task_C_v1_10_3/font_discovery_policy.json')
plan['batches']=[{'batch_id':b,'identities':frozen_by[b]['identities']} for b in plan['batch_ids']]
for b in plan['batches']:
    f=next(x for x in formal['batches'] if x['batch_id']==b['batch_id'])
    assert b['identities']['sha256']==f['identities']['sha256']==sha(b['identities']['path'])
plan['relocations']=loc
plan['runtime_cbound']={b:None for b in auth.BATCH_IDS[6:]}
capacity=load(P/'CAPACITY_BY_RECORDING.json')
caprows={(x['batch_id'],x['recording_id']):x for x in capacity['rows']}
for bid in plan['batch_ids']:
    l=plan['batch_limits'][bid]
    l.pop('index_logical_bytes',None);l.pop('index_reservation_bytes',None)
    l['index_maximum_reservation_bytes']=134217728
    for rid,r in l['recording_limits'].items():
        v=caprows.get((bid,rid))
        if v:
            r['logical_limit_bytes']=v['publication_logical_initial_bytes']
            r['reservation_bytes']=v['publication_reserved_initial_bytes']
        r['runtime']={'logical_limit_bytes':67108864,'reservation_bytes':67174400}
        assert sem.reservation_for_logical_limit(logical_limit_bytes=r['logical_limit_bytes']).reservation_bytes==r['reservation_bytes']
    l['max_recording_reservation_bytes']=max(r['reservation_bytes']+r['runtime']['reservation_bytes'] for r in l['recording_limits'].values())
plan['batch_limits']={b:plan['batch_limits'][b] for b in plan['batch_ids']}
plan['budget_policy']['future_index_policy']='MAXIMUM_RESERVED_PER_REMAINING_INDEX'
plan['budget_policy'].pop('index_scalable_bytes_per_remaining_anchor',None)
plan['budget_policy'].pop('per_batch_index_overhead_upper_bytes',None)
plan['runtime_work_paths']['conversion']='separate per-recording runtime; preexit HELD -> child wait/fence -> close residual -> publication commit; both terminal before next'
plan['normal_runtime_lifecycle_pending_scope']={'normal_owned_runtime_close':False,
    'failure_residual_close':False,'note':'Normal lifecycle is implemented in bound C code; future approval scope must distinguish it from failure cleanup. No permission granted here.'}
srcroot=R/'task_CL_v0_51_recovery_prep/C_index_only_b/evidence_b/readback_final/files'
ix=localize(load(srcroot/'config/item1_exact_regenerated.json'))
ix['source']['failure_receipt']=bind(srcroot/'config/original_failure_receipt.json')
ix['source']['revalidation_registry']=bind(srcroot/'revalidation/ISOLATION_REGISTRY.json')
plan['index_recovery_source']=put(OUT/'INDEX_SOURCE_TEMPLATE_EVIDENCE_ONLY.json',ix)
plan['historical_revalidation_registry']=ix['source']['revalidation_registry']
plan['recovery_contract']={'schema':auth.RECOVERY_SCHEMA,'start_batch_id':auth.BATCH_IDS[5],
    'batch_actions':copy.deepcopy(auth.RECOVERY_ACTIONS),'completed_batch_evidence':{b:None for b in auth.BATCH_IDS[:5]},
    'batch6_source_registry':plan['historical_revalidation_registry'],
    'source_213_risk':{'accepted':False,'scene_count':213,'evidence':bind(P/'SOURCE_213_RISK.md')},
    'old_held_exact_exception':{'token':auth.OLD_HELD_TOKEN,'state':'HELD','reserved_bytes':1073741824,
        'actual_written_bytes':0,'close_or_release':False,'broaden':False,'binding':plan['held_exception']['binding']},
    'general_resume':False,'automatic_failed_resume':False,'reconvert_completed_batches':False,
    'code_config_scope':auth.recovery_code_config_scope(plan)}
plan['completed_batch_evidence']=[]
if isinstance(plan.get('first_batch_reuse'),dict):
    plan['first_batch_reuse']['status']='HISTORICAL_ONLY_NOT_A_SUBSTITUTE_FOR_COMPLETED_1_TO_5_BINDING'
pb=put(OUT/'MACHINE_PLAN_CANDIDATE.json',plan)
pending={'approved':False,'production_authorized':False,'scope':'PENDING_NOT_EXECUTABLE','mode':'PRODUCTION',
    'continuation_mode':auth.RECOVERY_TAG,'plan_sha256':pb['sha256'],'batch_ids':plan['batch_ids'],
    'endpoint':plan['endpoint'],'scheduler_config_sha256':plan['scheduler_config']['sha256'],
    'output_namespace':None,'cpu_processes':1,'internal_threads':1,'load_data_workers':1,
    'gate_environment':'unitraj_cu128','recovery_contract':copy.deepcopy(plan['recovery_contract']),
    **{k:False for k in ('wayformer','full_h5','training','retry','scheduler_restart','close_held','general_resume','automatic_failed_resume','reconvert_completed_batches')}}
ab=put(OUT/'PENDING_APPROVAL.json',pending)
put(OUT/'START_COMMAND_CANDIDATE.txt',
    'TEXT ONLY. NOT EXECUTABLE: missing bindings and deployment namespace. Do not flip approved to run.\n'
    '<bound-convert-python> -B <deployed-v03>/code/production_cli.py run --plan <FINAL_BOUND_PLAN> --plan-sha256 <FINAL_SHA> --approval <FUTURE_EXTERNAL_APPROVAL> --approval-sha256 <FUTURE_APPROVAL_SHA>\n'
    'Current incomplete local candidate SHA: '+pb['sha256']+'\nNo SSH, deployment or command execution performed by this packaging step.\n')

# Bounded source lookup: only supplied manifests, frozen inputs, C/E contracts and D046 bindings.
with gzip.open(frozen['a_list']['path'],'rt',encoding='utf-8') as f:a_fields=next(csv.reader(f))
with gzip.open(frozen['fixed_dispatch']['path'],'rt',encoding='utf-8') as f:dispatch_fields=next(csv.reader(f))
requirements=['start_token','start_timestamp_us','end_timestamp_us','map_version','expected_tokens_sha256']
source_search={'checked_sources':[bind(P/'SOURCE_SHA256_MANIFEST.json'),bind(P/'FROZEN_BATCH_BINDINGS.json'),
    bind(R/'task_D_v0_27_production_contract/outputs_final/DEPLOYMENT_SOURCES_AT_OFFICIAL_ROOT.json'),bind(D/'bind_runtime_rows.py')],
    'a_header':a_fields,'fixed_dispatch_header':dispatch_fields,
    'missing_in_A_header':[x for x in requirements if x not in a_fields],
    'missing_in_dispatch_header':[x for x in requirements if x not in dispatch_fields],
    'bound_runtime_files_in_supplied_manifests':[x for x in old_sources if any(t in x['path'].lower() for t in ('runtime_batch','cbound','runtime_rows.json'))],
    'source_requirement_lines':lines(C/'CONTRACT.txt',['runtime_cbound','start_token','完整行对象']),
    'builder_lines':lines(D/'bind_runtime_rows.py',['sqlite3.connect','SELECT','start_token','expected_tokens_sha256']),
    'not_a_global_absence_claim':True,'no_source_database_or_server_read':True}
put(OUT/'BOUNDED_BINDING_LOOKUP.json',source_search)
gaps=[
 {'id':'B01','field':'runtime_cbound[0007..0020]','status':'NOT_FOUND_IN_CHECKED_LOCAL_BINDINGS','required_fields':requirements,
  'scope':'436 recordings / 49751 anchors','evidence':'BOUNDED_BINDING_LOOKUP.json','action_taken':'null entries, no invented tokens or arithmetic timestamps'},
 {'id':'B02','field':'recovery_contract.completed_batch_evidence[0001..0005]','status':'NOT_ASSEMBLED_FROM_ORIGINAL_ACCEPTANCE_RECORDS',
  'required_envelope_fields':['plan','approval','accepted_receipt','manifest','index','gate_result'],
  'required_accepted_fields':['status=PASS','batch_id','plan_sha256','manifest','index'],
  'source_lines':lines(O/'code/recovery_glue.py',['def validate_completed_prefix','historical accepted','historical approval']),
  'note':'Existing reports are not fabricated into a new historical PASS; first-batch legacy shape must be mapped from retained raw evidence. Scope-limited local inventory has not yielded the complete set.'},
 {'id':'B03','field':'historical_revalidation_registry / source_213_risk','status':'PRODUCTION_REGISTRY_AND_EXTERNAL_RISK_ACCEPTANCE_PENDING',
  'existing_registry':plan['historical_revalidation_registry'],'note':'Existing registry is isolation, not production. Candidate risk.accepted remains false; external contract requires matching final plan/risk, therefore final bytes/SHA must be frozen only after the user decision.'},
 {'id':'B04','field':'index_recovery_source.source','status':'PARTLY_SERVER_ONLY_HISTORICAL_BINDINGS',
  'bindings':ix['source'],'note':'No SSH, source-ledger read or replacement. Existing isolation source bindings are evidence only, not an approved production recovery request.'},
 {'id':'B05','field':'final deployment/output/run identity and approval','status':'PENDING_NULL','note':'No server namespace created; candidate is not an executable final plan; all production authorization false.'},
 {'id':'T01','field':'accepted actual C dispatcher/index-only + E native H5 integration','status':'NOT_RUN',
  'note':'CLI positive external execution boundaries are stubs. Real C index function rejects isolation authority; real C dispatcher stops at Linux /proc preflight. E prepare_writer is real, E execute/H5 is not run. No formal whitelist bypass.'},
 {'id':'T02','field':'historical source/order effects and realtime preflight','status':'UNCHANGED_PRIOR_LIMITS',
  'note':'151 SHA differences are not relabeled equal; no preprocessing-equivalence claim, no fresh df/HELD/service/source proof. Original candidate gaps remain where not explicitly superseded.'}]
put(OUT/'MISSING_ITEMS.json',{'items':gaps,'prior_candidate_missing':bind(P/'MISSING_ITEMS.json'),'production_decision':'NOT_MADE'})
put(OUT/'FORMAL_AND_E_BINDING.json',{'formal_plan':bind(formalpath),'writer_registered_formal_sha256':writer.FORMAL_PLAN_SHA,
    'registration_matches':True,'a_list':frozen['a_list'],'frozen_inputs':bind(P/'FROZEN_BATCH_BINDINGS.json'),
    'batch6_expected':{k:frozen_by[auth.BATCH_IDS[5]][k] for k in ('recordings','anchors','sample_anchors','sample_targets_per_model','sample_ego_training_targets','expected_scene_sdc_mappings')},
    'E_entry':bind(E/'code/run_dynamic_autobot_sample.py'),'E_shared':bind(E/'code/external_approval_contract.py'),
    'read_config':plan['native_E']['read_config'],'template':plan['native_E']['template'],
    'actual_path_evidence':baseline['E']['actual_path_evidence'],'interpreter':baseline['E']['interpreter'],
    'C_guard_installed':False,'comparison_shell_used':False,'native_H5_test_this_round':False,
    'claim':'Static registered-plan binding and real adapter preparation only; not actual preprocessing execution.'})
put(OUT/'BUDGET_BINDING.json',{'capacity_source':bind(P/'CAPACITY_BY_RECORDING.json'),
    'historical_budget':bind(P/'BUDGET_RECOMPUTATION.json'),'historical_headroom':bind(P/'HEADROOM_TABLE.json'),
    'capacity_totals':capacity['totals'],'future_index_reserved_max_bytes':15*134217728,
    'runtime_reservation_per_recording_bytes':67174400,'remaining_runtime_count':436,
    'four_hard_gates':['available - inflight_unwritten - next >= 4000000000000',
      'available - inflight_unwritten - total_future >= 4000000000000',
      'stage.committed + stage.reserved + stage.fixed + stage.future <= stage.cap',
      'stage.committed + stage.reserved + stage.fixed + stage.next <= stage.cap'],
    'actual_function':bind(O/'code/budget_forecast.py'),'real_time_claim':False,
    'batch6_original_recording_future_reservation':0,'new_index_count_6_to_20':15,
    'headroom_peak_unknown_policy':'Use retained recorded peaks only; do not substitute estimates.'})
results={name:bind(O/'test_results'/name/'RESULT.json') for name in ('attempt01','attempt02','interface_boundaries01','regular_regression01','regular_regression02')}
put(OUT/'TEST_EVIDENCE_INDEX.json',{'results':results,
    'recovery_main':{'matched':27,'total':27,'scope':'actual D CLI with external RPC/SDK/H5 boundary stubs'},
    'regular_regression':{'first_space_path':{'matched':7,'total':14},'identical_source_no_space':{'matched':14,'total':14}},
    'supplement':{'matched_call_count_and_exit':3,'total':3,'actual_classification':{
      'approval_mode_mismatch':'actual shared authorization rejects environment mismatch',
      'actual_C_index_isolation_reject':'actual C dispatch_index_only rejects fixed isolation authority before RPC',
      'actual_C_dispatch_isolation_reject':'actual D adapter -> actual C RecordingDispatcher.dispatch stops at Linux /proc preflight; NOT an authorization proof'}},
    'real_functions':['D validate/run/Forecast.check/quiescent/gate checks','E shared authorize/request validation and D prepare_writer',
       'C index_validation_record and resolve_validated_index'],
    'stubbed':['server preflight','RPC transport/local synthetic SQLite rows','accounting file writer','C successful execution','SDK','H5 and target checker output data'],
    'extra_limits':['attempt01 budget-next initially hit invalid capacity validation; attempt02 uses documented synthetic oversized next argument into real Forecast.check',
       'isolation_as_production case hits formal-plan whitelist before authority; supplemental mode mismatch separately checks shared authorize',
       'No successful original C native conversion, real H5, Linux lifecycle or production task run this round'],
    'production_operations':0})
report='''固定 batch6 recovery glue v0.3：本机实现与有界合成验收事实
========================================================
本次无 SSH、部署、生产 RPC、原账本操作、HELD 关闭、SDK 转换、H5、训练或新委派。
新 CLI 固定第6批 index-only -> AutoBot gate -> 原7–20循环；恢复分支传最终总计划及外部批准，不生成内部 authorization=true 的 C 私有计划。普通分支原范围规则保留。

结果范围
1. attempt02 27/27 对应预期调用顺序/拒绝；原始计划、批准夹具、SQLite、trace 和错误均保留。正例记录 index6/gate6/dispatch7 各一次；没有进入原场景转换分支，原提交仅引用。转换/RPC/H5为桩，不是服务器原生接合。
2. 三补充用例匹配调用次数/exit：模式错配实际共享校验拒绝；真实 C index-only 函数拒绝隔离批准；真实 D adapter 调用 C dispatcher 后在 Windows 缺 Linux /proc 时拒绝，尚未进入 C 授权/预占。最后一项不能冒充 C 正向运行。实际参数/总SHA/private_c_plan_exists记录在 trace。
3. 原常规14例：原空格路径7/14，旧 launch_barrier/os.execv 在 Windows 把脚本路径截在空格；相同生产源码无空格副本14/14。未改生产启动器；两轮记录均保留。
4. 真实运行了 C 索引验收记录生成/解析函数、E共享授权与请求校验、E adapter prepare_writer、D完整准入/预算/结果检查。没有运行 E execute/H5，也未绕过正式计划白名单。正式注册SHA已独立对照，静态相符不等于 writer 已运行。

候选与缺项
MACHINE_PLAN_CANDIDATE.json 是明确 executable=false 的不完整候选，不是可批准直接执行的最终计划。全部正式批准false、213风险false；第6批24rec/3532场景、冻结24压力样本/859目标/21ego/24sdc是预期，不是新实测。
runtime_cbound 7–20 的 start_token/start/end/map_version/expected_tokens_sha256 未从已检查本机绑定取得，不能用算术或猜值填补。完成1–5原始审批/回执规范化集合尚未齐；ISOLATION registry 不冒充生产registry；原冷副本/旧spec仍有仅服务器路径绑定。缺项逐字段和需求源码行见 MISSING_ITEMS/BOUNDED_BINDING_LOOKUP。
真实完整 C/E 接合仍未实测；不因本机桩通过作生产放行判断。

预算与生命周期
四硬闸保留；7–20 recording提高25%初始=max，runtime67174400B每笔，6–20新索引15笔各最大预占128MiB；batch6旧场景未来预占0。实测提交/峰值只引用已有表，不造实时数。C正常runtime双预占生命周期源码不改，失败残留无自动关闭/重试。
失败/超时不进入后项；仍活子进程不自动杀。目标已存在/run已开始拒绝。旧1GiB例外未扩大；入口没有 close-held。

权限事件
本机补丁一次被审核因旧停止指令拒绝；父会话提供停止之后07:22重新授权证据后，只重试该补丁一次成功。未换工具绕过，先前结果保留。其后仅本机补充测试和本交付。
''' 
put(OUT/'REPORT.txt',report)
handoff={'schema':'task-d-batch6-glue-v03-handoff','status':'LOCAL_GLUE_IMPLEMENTED_SYNTHETIC_TESTS_RECORDED_FINAL_PRODUCTION_BINDINGS_INCOMPLETE',
    'production_authorized':False,'approved':False,'native_end_to_end':'NOT_RUN','controller':bind(O/'code/production_cli.py'),
    'recovery_module':bind(O/'code/recovery_glue.py'),'candidate':pb,'pending':ab,'report':bind(OUT/'REPORT.txt'),
    'missing_items':bind(OUT/'MISSING_ITEMS.json'),'verification':verifybind,'tests':results,'production_release_decision':'NOT_MADE'}
put(O/'HANDOFF.json',handoff)
files=[{**bind(p),'relative_path':p.relative_to(O).as_posix(),'bytes':p.stat().st_size}
       for p in sorted(O.rglob('*')) if p.is_file() and p.name!='FILES_SHA256.json']
manifest=put(O/'FILES_SHA256.json',{'schema':'all-delivered-files-sha256-v1','files':files})
print(json.dumps({'handoff':bind(O/'HANDOFF.json'),'candidate':pb,'pending':ab,'manifest':manifest,
    'files':len(files),'C_verified':len(verification['C']),'E_verified':len(verification['E']),
    'prior_sources_unchanged':len(verification['prior_source_inventory'])},ensure_ascii=False))
