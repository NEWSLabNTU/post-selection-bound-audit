"""29N item 2, offline assembly of evidence. No resolver for any live object."""
import ast
from hashlib import sha256
import json
import re

PINS = {
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md","c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt","e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
5: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
6: ["cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md","730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"],
7: ["cl1332_mtr_nuplan_118\\dev08_29m\\HANDOFF_DEV08_29M.md","41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"],
8: ["cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_F3_29M.md","fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"],
9: ["cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_SCORE_29M.md","75003758357b36e88a0f232158d3c1898324e096b5d567624ce900826d54f9ea"],
10: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\HANDOFF_ADAPTER_29M.md","18d487588a7a6b53ca9ad5ceb9e30c7b425cbb8d058a02a330512ef157f5e199"],
11: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\CLAIMS_HANDOFF_ADAPTER_29M.txt","066e0d0894f2f936c7b79b688ed4ec8410d9fb7c4a3d3cc9ed90d20f0c201499"],
12: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\intake_n.py","5b018d6352f2224c00919d893e139ca1ac7924fe80193abc251ad828ac1d2f77"],
13: ["cl_mainline_mtr_nuplan_heldout_20261225\\CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt","facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"],
14: ["cl1332_mtr_nuplan_118\\exec\\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md","2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"],
15: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt","2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"],
16: ["cl1346_mtr_nuplan08_release_20261225\\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md","eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"],
17: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],
18: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],
19: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\preconditions.py","f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"],
20: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\packing_gate.py","9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"],
21: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\order_gate.py","1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"],
22: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],
23: ["cl1332_mtr_nuplan_118\\dev08_29m\\RECORD_DEV08_29M.txt","97e273f838452bd70040e48b7e811f139f2d6d31b585e24365cc78b756aa63ab"],
24: ["cl1332_mtr_nuplan_118\\dev08_29m\\ORDER_08.in.json","0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c"],
25: ["cl1332_mtr_nuplan_118\\dev08_29m\\PACKING_08.in.json","6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db"],
26: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_HANDOFF_DEV08_29M.txt","69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1"],
27: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_REQUEST_DEV08_F3_29M.txt","53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd"],
28: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_REQUEST_DEV08_SCORE_29M.txt","9c91fdfed85af6feba9ab73cdbe7759a1a3c9a9b8a593aaed410776036f5c148"],
29: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\adapter08.py","bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9"],
30: ["cl1332_mtr_nuplan_118\\exec\\report_s08\\DIGESTS_S08.txt","b48e6f416a28ebfc3989983d981bb6bcb8484f51b26d95c7045420dd5e477cca"],
31: ["cl1332_mtr_nuplan_118\\exec\\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md","32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"],
32: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\HANDOFF_CAUSE_118_28.md","5f69a75d746736a16e67793bd540cfb5e490d07c3551ae2f180b1736317bb152"],
33: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\CLAIMS_HANDOFF_CAUSE_118_28.txt","ef9162d461a8a5946b6f62e86fb0ff7beaf59a8e806b60bf4e54cca6fe9d2183"],
34: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_T01_P01_B01.md","0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7"],
35: ["cl1332_mtr_nuplan_118\\pc_b01_scope_1228\\scope02\\REPORT_B01_SCOPE_02.md","936b5a0db9244843970ca23f538025a00708f5cddefe53200373fa370faaf08e"],
36: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\REPORT_DEV08_PREP.md","b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810"],
37: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_I01_r2.md","25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"],
38: ["cl1332_mtr_nuplan_118\\exec\\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt","b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8"],
39: ["cl1346_mtr_nuplan08_release_20261225\\CLAIMS_RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.txt","dc4768fcf3801ca9d5c3d39afb204d8b597e83bf21d36e2c083b95f095522396"],
40: ["cl1332_mtr_nuplan_118\\exec\\CLAIMS_PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.txt","ae724b3b11944c469bf0303c8b1fa46de95a80c96787ddbf07fcc97abe62c44f"],
41: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\CLAIMS_REPORT_DEV08_T01_P01_B01.txt","69e071492be7fd4d20d947fa40308e88e98ef84ea58d4c9a5b381ceb935a3b3d"],
42: ["cl1332_mtr_nuplan_118\\pc_b01_scope_1228\\scope02\\CLAIMS_REPORT_B01_SCOPE_02.txt","c234e11355160449af81f20caaca0cfe9390956ee4995eac9a42667fdee65ea3"],
43: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\CLAIMS_REPORT_DEV08_PREP.txt","c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80"],
44: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\CLAIMS_REPORT_DEV08_I01_r2.txt","e42c0baa2dfa2fb86ee7939c1b03c017191d8c37c681b7955c2d35e73fb37e00"],
}
PAIRS = {1:2, 6:13, 7:26, 8:27, 9:28, 10:11, 14:38, 16:39, 31:40,
         32:33, 34:41, 35:42, 36:43, 37:44}
GATE = 'minimum_usability_gate'
SCORE = 'scoring'
HEX = r'[0-9a-f]{64}'

def claim(doc, key):
    row, = [s for s in doc.splitlines() if s.startswith(key+' | ')]
    return row

def constants(doc, names):
    return {s.targets[0].id: ast.literal_eval(s.value) for s in ast.parse(doc).body
            if isinstance(s, ast.Assign) and isinstance(s.targets[0], ast.Name)
            and s.targets[0].id in names}

def i01(text):
    row = claim(text, 'C2905').split(' | ',4)[4]
    return json.loads(row[row.index('{'):row.rindex('}')+1])

def ledger_table(text):
    return {name: digest for digest, name in
            (s.split(None,1) for s in text.splitlines() if re.match(HEX+r'\s',s))}

def digest(i):
    return PINS[i][1]

def record(text, key, line):
    obj = json.loads(text)
    field = 'decision' if key == 'ORDER' else 'comparison'
    return dict(excerpt_sha256=digest(24 if line==37 else 25),
                owner_source_sha256=digest(15), words_record_sha256=digest(23),
                decision_source_sha256=digest(6), reviewed_text_sha256=digest(13),
                source_line=line, signed_disposition=obj[key+'_OWNER'][field],
                original_words_sha256=sha256(obj[key+'_RULING']['rationale'].encode()).hexdigest(),
                reviewer=None, live_owner_ref=None, investigation_ref=None, ruling_ref=None)

# Rows are addressed to issuers, not commands to collect data. A gap means no
# production binding is supplied here. It says nothing about remote existence.
NEEDS = [
 ('C1','both','08 原出具岗与登记保管岗','08 包和登记',
  '只补有效登记版本及 registration_sha256、08 入口包与部署版本凭据。核 PLAN_SHA、SEED、FORMAL、CHECKPOINT 对上本表，生产作业摘要不代入口包。','C18:37-54 C17:58-66 C31:C49'),
 ('C2','both','08 正式账与缓存保管岗','原域映射',
  '只补正式 INDEX 与缓存当前受控引用和原域同版核对、CL807 window_ordinals 规范序列的独立摘要及生成口径。按本表比对，不交清单或窗标识。','C19:18-39 C22:35-40 C37:C2905'),
 ('C3','both','08 生产门出具岗','同源双回执',
  '补生产 RANK 与保留 over_line 的 B10 原引用及审核过的出具版本。同一 binding 和 window_set，两者 code_sha256 一致。RANK 须 pass 且完整分种类支持一致。B10 须有正 informative 与 raw_sha256、order_sha256。先确认超线出具路径，不改原判、不重跑。','C19:40-57 C34:48 C36:C2817'),
 ('C4','both','08 查因出具岗与原审查岗','次序原父件',
  '补与同一 B10 和检查点相连的完整 investigation、judgement/geometry/forward/cause 摘要、原处置引用、实名复核及 order_decision。核 complete、cause_resolved、原四项与 include，沿句一，勿重签原话。','C21:21-35 C06:37 C24'),
 ('C5','both','08 A1 与分组登记保管岗','非演练匹配支持',
  '补同颗登记与 f3_inputs 的同版来源，含 scorer、eligibility、windows、matched、scene_manifest 的独立绑定。核 a1、注册匹配数、有序 identities_sha256 三方一致及全窗 groups 一一覆盖凭据。只回数量和摘要凭据，不回名册。','C22:24-37,69-81 C17:78-86 C08:18'),
 ('G1','f3','负责人经原统筹','判定专批',
  '仅在核齐判定精确范围后补本颗 dev 原用途 minimum_usability_gate 专批有效引用。','C08:4,18-21 C15:3 C18:37-54'),
 ('S1','score','08 证书与装批出具岗','证书与比较父件',
  '只补证书 INDEX 受控映射及同双索引的 P01 packing、DIFFERENCES 和差异摘要独立凭据，核 hold 与支持顺序。','C34:42 C19:60-75 C20:8-41'),
 ('S2','score','08 装批查因出具岗与原审查岗','独立裁定与回执',
  '补绑定该 packing 的完整查因、处置父件及实名复核 decision，沿句二。另补原函数独立保存的 receipts.disposition，复核两者绑定和 settled、include。','C20:8-41 C19:68-75 C06:41 C25'),
 ('S3','score','08 原判定保管岗','同颗判定核收后才有',
  '仅在原判定通过并核收后引用非构造 F3 主备一致凭据与 G1 原引用。核 dev、正式账、身份、比较、实际读取数和通过状态，不重开。','C09:19 C19:60-68 C17:98-103'),
 ('S4','score','负责人经原统筹','评分另批',
  '在同颗判定通过且评分范围核实后，另补本颗 dev scoring 专批有效引用。不能复用判定权限。','C09:4,18-20 C18:37-54 C15:3'),
 ('R1','each','统筹与原入口保管岗','各笔临发单独核',
  '逐笔核原授权和登记、非草稿及有效期、入口字节与环境、受控编号未用、共用日志连续、主备分离、资源及无冲突和撤回。此件不占号。','C07:24-30 C08:19-21 C09:20 C01:4-6')
]

def build(src, stage):
    assert stage in ('f3','score')
    score = stage == 'score'
    d = i01(src[37])
    t = ledger_table(src[30])
    code = constants(src[29], ('BASE','EXTRA'))
    def ledger(role):
        return dict(index_sha256=d['indices'][role], ledger_jsonl_sha256=d['ledgers'][role],
                    header_sha256=d['headers'][role],
                    production_job_sha256=t['prod_'+role+'_s08 job_sha256'],
                    production_program_sha256=t['prod_'+role+'_s08 program_sha256'],
                    live_reference=None)
    kinds = re.search(r'分别为 (\d+)、(\d+)、(\d+)',src[37].splitlines()[23])
    support = dict(zip(('S0','delete','replace'),map(int,kinds.groups())))
    flags = {k: v=='true' for label in ('C06','C13')
             for k,v in re.findall(r'"([ND][1-4])": (true|false)',claim(src[6],label))}
    fields = dict(seed=d['seed'], checkpoint_sha256=d['checkpoint_sha256'],
                  formal_sha256=d['indices']['formal'], cache_sha256=d['cache'],
                  input_window_set_sha256=None, code_sha256=None)
    roles = code['BASE'] + (code['EXTRA'] if score else ())
    report = dict(
        format='dev08-pc-evidence-only-29n', stage=stage, purpose=SCORE if score else GATE,
        split='dev', executable=False, signed_request=None, serial=None,
        authorities={p:None for p in ((GATE,SCORE) if score else (GATE,))},
        unfilled_parents={k:None for k in roles},
        references={str(i):{'source':PINS[i][0],'document_sha256':digest(i)}
                    for i in ([1,6,7,9 if score else 8,10,13,14,15,16,17,18,19,21,22,23,24,
                               29,30,31,32,34,35,36,37]+([20,25] if score else []))},
        anchor={'I01_complete_sha256':d['sha'], 'inputs_receipt_sha256':d['inputs_receipt'],
                'list_sha_as_recorded':d['list_sha'], 'windows_as_recorded':d['windows'],
                'source':'C37:C2905,C2908. No inference to A1 or CL807.'},
        formal=ledger('formal'), expected_binding=fields,
        production_support=dict(windows=d['n_windows'],actions=d['actions'],by_kind=support,
                                source='C14:C05-C07 C37:22-24,C2905. Display categories only.'),
        RANK=dict(reconstruction_sha256=d['rank_sha'], ties_sha256=d['ties_sha'],
                  receipt_sha256=None, required_status='pass',source='C37:24,27-28 C34:48'),
        B10=dict(observed='over_line', issuance_reached=False, receipt_sha256=None,
                 raw_sha256=None,order_sha256=None,informative=None,
                 source='C34:48,C2919 C35:14-15 C36:C2817'),
        order=dict(flags=flags, citation=record(src[24],'ORDER',37),
                   source='C06:C06,C13,37 C15:1-3 C21:21-35 C24'),
        registry=dict(checkpoint_basis=claim(src[31],'C49').split('contains ')[-1].strip('"'),
                      registration_sha256=None, live_package_sha256=None,
                      source='C31:C49,C50 C18:37-54 C17:58-66'),
        cache=dict(index_sha256=d['cache'], live_reference=None, source='C37:C2905 C22:37'),
        A1=dict(matched_count=None, identities_sha256=None, a1_ref=None, groups_ref=None,
                f3_inputs_ref=None, rehearsal_allowed=False,
                source='C22:24-37,69-81 C17:78-86'),
        need_ids=[i for i,s,*_ in NEEDS if s in ('both','each',stage) or (score and i=='G1')],
        mapping=dict(index='C37:C2905 indices by role, C19:30-40,60-61',
                     production='C30:2-10 C14:C05-C07,C45-C47 C16:C02-C03 C31:12-13',
                     registration='checkpoint rule only, C31:C49. Not an entry release.',
                     stages='C29:28-30,151-159 interface only. Live parents stay empty.'))
    if score:
        report.update(certificate=ledger('certificate'),
                      F3=dict(accepted_ref=None,original_authority_ref=None),
                      packing=dict(observed='hold', certificate_role='comparison_only',
                                   historical_compare_sha256=t['prod_r1/full_compare_s08/FULL_formal_vs_certificate_s08.json'],
                                   historical_cause_sha256=t['prod_r1/cause_full_s08/JUDGE_FULL.out'],
                                   receipt_sha256=None,differences_sha256=None,
                                   citation=record(src[25],'PACKING',41),disposition_ref=None,
                                   source='C30:13,25 historical only. C34:42 C06:41 C20:8-41 C25'))
    return report
