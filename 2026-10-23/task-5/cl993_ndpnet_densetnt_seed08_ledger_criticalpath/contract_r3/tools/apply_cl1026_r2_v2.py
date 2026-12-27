
from pathlib import Path
import hashlib,difflib,re
t=Path(r'D:\Codex\2026-10-23\task-5')
d=t/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3'
s=d/'DRAFT_CONTRACT_R3_20261211.md'
review=t/'cl1026_contract_r3_review/REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md'
review_rc=review.with_name('CLAIMS_'+review.stem+'.txt')
old_rc=s.with_name('CLAIMS_'+s.stem+'_2.txt')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
for p,h in [(s,'08b8c54d4f7cbafdfc60c028f08b541d316c5f863f6506faf11dd9e6e78fc0f4'),(review,'d90c18844ef04a37afef9fb417e837d4dde754f5801aba77747499f9e543a618')]:
    if sha(p)!=h: raise SystemExit('MISMATCH '+p.name)
    rc=(old_rc if p==s else review_rc).read_text(encoding='utf-8').splitlines()
    if rc[-1]!='RESULT: PASS' or h not in rc[1]: raise SystemExit('MISMATCH receipt '+p.name)
a04=(t/'cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md').read_text(encoding='utf-8').splitlines()
r2=(t/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/analysis_spec/REVIEWED_WOMD_ANALYSIS_SPEC_r2.md').read_text(encoding='utf-8').splitlines()
a=s.read_text(encoding='utf-8').splitlines()
b=a.copy()
def replace_line(i,old,new):
    if b[i-1].count(old)!=1: raise SystemExit('MISMATCH line '+str(i))
    b[i-1]=b[i-1].replace(old,new)
replace_line(96,'Before all three seeds are read, any two-seed summary is labelled two-seed interim and stays in internal material, out of paper tables [C96]. Fallback: if the third seed\'s training or main ledger fails, or the owner rules before any truth read that the third seed cannot be completed in time, the r2 two-seed adaptation text returns for that model with its labels, and that decision is recorded in the ledger before any reading [C90][C91]',"Before any truth read for a model, all three main ledgers must be complete and their readbacks accepted, unless the owner has already entered that model's fallback decision in the ledger before its first truth read; the applicable training and access requirements still apply [C213][C210]. Before all three authorized main reads in the three-seed path are complete, a two-seed interim summary stays internal and out of paper tables [C96]. The owner may select the fallback if the third seed's training or main ledger fails, or if the owner determines before any truth read that the third seed cannot be completed in time [C90][C91][C210]. Restore r2 lines 56 (E5: two-passer label and reporting scope), 59 (E8: require model-specific signoff for the two-seed adaptation), 69 (K3a: the 06/07 pair only), 70 (K3b: original three-seed transfer unavailable), and 90 (joint/noise dependency: original three-seed uses not authorized) for that model only [C200][C210]. The fallback does not confer new access or turn two seeds into support for any three-seed-only claim [C02][C210]")
replace_line(100,'三颗规则、阶段性标注与后备文字照方案 1.1','三颗规则与阶段性标注照方案 1.1；正文把模型级主账本回读、事先后备决定及恢复的 r2 各行写明 [C210][C213]。后备理由照方案')
replace_line(101,'补充 02 已把噪声挪到主线读数之后','补充 02 把噪声从主读取的前置条件中移出')
replace_line(101,'这是我的改写，不是裁定；统筹可以改回方案原文 [N03]','统筹已接受这一触发；是否为某个模型启用后备仍须负责人在该模型任何真值读取前决定并记台账 [C210]')
replace_line(128,'reading thresholds are unchanged [C59]',"reading thresholds are unchanged [C59]; for these two models, use the registered WOMD sentences below with only the slot-count substitutions 14L → 31L and √14 → √31 [C210][C211][C212]")
for i,k in [(244,'14L'),(248,'√14')]:
    if a04[i-1].count(k)!=1:raise SystemExit('MISMATCH A04 wording')
phrase1=a04[243].strip().removeprefix('> ').replace('14L','31L')
phrase2=a04[247].strip().removeprefix('> ').replace('√14','√31')
replace_line(190,'Outputs go through rows added by a reader specification amendment,','Use the registered Lloss tiers L ≥ 0.80, 0.50 ≤ L < 0.80, and L < 0.50 without change, plus the registered seed-tier discordance qualifier and suppression/unavailable rules [C41][C200][C214]. Apply the S3 architecture-secondary sentence form to the named model and the WOMD evaluation set; use the templates below, not the original nuPlan shared-recordings wording [C210][C214]. Outputs go through rows added by a reader specification amendment,')
replace_line(210,"it does not wait for any noise product [C57][C58][N01]","it does not wait for any noise product and may open only once the model-level E8 pre-read condition and the applicable access conditions have been satisfied [C57][C58][C210]")
replace_line(211,"Noise production follows the main readings: first","Noise production follows main-ledger production, not access to the main readings: first")
replace_line(211,"each model starts once its main-reading production no longer holds a card","each model may start when its main-ledger production no longer holds a card and a card is available")
replace_line(211,"K2, the streams, gates and thresholds are fixed in this contract before the first main truth read, so noise production follows text fixed before any outcome; the main readings are known when noise is produced, and this is disclosed [N01]","K2, the streams, gates and thresholds are fixed by this contract before the first main truth read; record and disclose for each seed whether its noise seal occurred before or after its own main truth read. No assumption is made that main readings are known during noise production [C210][C215]")
replace_line(212,"Each noise read opens truth after that seed's noise gates pass and its positive noise predictions are sealed with digests; cross-seed terms use the scalars each seed's processes wrote and read no truth again [C66][C67]","Before any seed of a model opens its separate noise read, require accepted pass receipts and digest-bound positive seals for all three registered seeds of that model in the noise reading, as well as separate release and access entries [C67][C210][C216]. Each seed's single noise read scores the sealed reading subset and any of the three sealed larger-amplitude N1/N1b curve blocks named in its pre-read inventory. Those curves are display-only. A scope missing one or more curve blocks must be fixed independently of the observed readings before release; any product not sealed and named at access stays unscored unless the owner separately rules. Do not start a second read simply because more products arrive. Cross-seed terms use existing scalars and do not reopen truth [C66][C210][C217]")
replace_line(273,"开真值之前核该颗的噪声闸回执与正幅预测的封存摘要 [C67]；算第 9、10 项，N2 不含 O [C60]","第一颗打开前核同一模型三颗的全部闸签收通过回执、正幅封存摘要及逐颗读取清单，另核独立放行与访问项 [C67][C210][C216]；每颗只评分清单上已封存的读法子集和曲线块，后到产物不补读，曲线不进读法；N2 不含 O [C60][C210][C217]")
replace_line(272,"算 T1 的范围；","进入前核 T1/E8 的模型级主账本回读，或负责人预先入账的两种子后备与相应签核；算 T1 的范围；[C210] ")
replace_line(275,"每颗两条，主读取一条、噪声读取一条，条目文字写明是哪一种","每颗获准的主读取、噪声读取各为独立条目，条目写明是哪一种；噪声未放行或不适用时不产生噪声访问记录")
replace_line(280,"统筹不同意就改回方案原文。","统筹已接受第二触发；本草稿不启用任何模型的后备 [C210]。")
replace_line(281,"是否还要在访问记录规则或台账里另记一条，由统筹定。","不另记偏离项；访问记录区分两种读取，统筹冻结时记台账 [C210]。")
for n,token in [(56,'| E5 '),(59,'| E8 '),(69,'| K3a '),(70,'| K3b '),(90,'| Two seeds '),(93,'Pending new-model site/product binding')]:
    if token not in r2[n-1]:raise SystemExit('MISMATCH r2 '+str(n))
dependency=r2[92].replace('Pending new-model site/product binding and applicable measured sensitivity evidence','S5/S6 site and product binding is fixed in K5; applicable measured planted-sensitivity evidence remains pending')
add={
    29:["| R3-15 | 93 | Projection inputs/sites and planted evidence | Site binding settled by K5; planted-sensitivity evidence remains pending [C210][C218] | CL1026 改 6 [C210] |"],
    96:[""],
    133:["","K31 采用 A04 的 WOMD 英文句，除了两处槽位替换外不改字；其余注册句及判据不变。[C210][C211][C212]","","```text",phrase1,phrase2,"```"],
    193:["","S5/S6 按 S3 的架构次要句式，具名模型与 WOMD 评估集，不声称与 nuPlan 的 S2 共用录制。到档子句及各种限定照原登记，不建立新阈值。[C210][C214]","","```text","On the WOMD evaluation set, the NDPNet architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value}).","On the WOMD evaluation set, the DenseTNT architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value}).","```"],
    247:["### R3-15 依赖行：站点与植入信号证据（r2 第 93 行）[C210][C218]","","```text",dependency,"```",""],
}
# The list addition follows the last existing numeric row, without splitting the table.
add[35]=add.pop(29)
add.pop(96)
idx=max(i for i,x in enumerate(b) if x.strip()=='```')
claims=[
'C210 | sha | T5\\cl1026_contract_r3_review\\REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md | '+sha(review),
'C211 | line | T5\\cl428_womd_addendum04_freeze\\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | contains "best of 14L"',
'C212 | line | T5\\cl428_womd_addendum04_freeze\\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 248 | contains "larger displacement prevents"',
'C213 | line | T5\\cl428_womd_addendum04_freeze\\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "三颗种子全部训练结束之后"',
'C214 | line | T5\\cl436_womd_reader_implementation\\s12\\stage\\dev33\\governing\\projection_sign\\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 128 | contains "the second architecture gave"',
'C215 | line | T5\\cl1017_ndp08_243_and_118_reuse\\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 28 | contains "各模型主线读数的生产不再占卡之后"',
'C216 | line | T5\\cl428_womd_addendum04_freeze\\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "对三颗种子都有签收的通过回执"',
'C217 | line | T5\\cl275_noise_controls_v0_2\\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"',
'C218 | line | T5\\cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\analysis_spec\\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 93 | contains "Pending new-model site/product binding"',
]
replace_line(1,'改动草稿（交统筹把关）','改动草稿第二稿（CL1026 七处修订，未冻结）')
add[6]=["","本稿只按 CL1026 改文字并同步对应的 R1 规格条文，第一稿字节保留。第 0 步：派发及第一稿与相邻 PASS 回执均相符；逐项依据未见反证。未启动任何训练、计数、真值读取或噪声生产；由统筹送跨族复审，再请负责人批准确切字节。[C210][N02]"]
add[idx]=claims
lines=[]
for i,line in enumerate(b,1):
    lines.append(line)
    if i==idx: lines.extend(claims)
    elif i!=idx+1:lines.extend(add.get(i,[]))
# Contract-base references below are inherited; assistant authored exactly the delta described above.
o=d/'DRAFT_CONTRACT_R3_20261212_r2.md'
diff=d/'DIFF_CL1026_CONTRACT_R3_DRAFT_1_TO_2.diff'
if o.exists() or diff.exists():raise SystemExit('output exists')
o.write_bytes(('\n'.join(lines)+'\n').encode('utf-8'))
ds=''.join(difflib.unified_diff([x+'\n' for x in a],[x+'\n' for x in lines],fromfile=s.name,tofile=o.name))
diff.write_bytes(ds.encode('utf-8'))
print(o,sha(o),sep='\n')
print(diff,sha(diff),sep='\n')
