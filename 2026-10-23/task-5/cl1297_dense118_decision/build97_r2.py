"""CL1297. PC text evidence only. No study inputs or remote calls."""
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import csv,re,json
here=Path(__file__).resolve().parent
refs={
 "C03": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\contract_r3_frozen\\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 "C01": [
  "cl1293_wf241_exit_archive\\REQUEST_CL1293.txt",
  "f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897"
 ],
 "C29": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_n1zero118\\FACTS_CL1077_01.txt",
  "49dd181c491c4b709a654acc26ff48d87d4c486ac94d6293b6e05d966e5f4db7"
 ],
 "C44": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1255_ready\\REPORT_CL1255A_133.md",
  "658f44425fd516e995a621e5a59e1ef44deef6d0acab60b1443481e535ec82a6"
 ],
 "C28": [
  "cl1292_dense118_identity\\LINKS_CL1292.tsv",
  "7e2942cbde46c0112c5e05c2530dd90b32310e94b64d7fbd66273665b9ab0cdb"
 ],
 "C23": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1153_export\\code\\export_first30.py",
  "718563da9cc197675aedbd3898a53fd7a409fcc2d3ecaced38a6ea15aa8cbd32"
 ],
 "C34": [
  "cl1194_gate_cl1192_ctrain_landed_on_241\\GATE_CL1194_CTRAIN_LANDED_ON_241.md",
  "1450e79ce2fdc189d709e1dbbf244dcafc3b5511703cd6e3d2f440dc6c2a0f99"
 ],
 "C18": [
  "cl1280_environment_evidence\\DENSE_CL1280_SEEDS.tsv",
  "4c14506c13665277fd2beebbf54982cb3761b8d6e1326cb0a8173f06cb93ca5c"
 ],
 "C11": [
  "cl1274_118_priority\\OWNER_CL1274.txt",
  "1a54a45c658c607f5520eaa8e238779781909dae90112ff411d60ca7bc7dce01"
 ],
 "C09": [
  "cl205_womd_training_registration\\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md",
  "9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313"
 ],
 "C14": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\DELIVERY_CL1017_06_DENSE_X118_MEASURE_20261211.md",
  "f43803d62b551181ef721b3b7c9bb954f80fe5420f5bc29cf3c74422293f7b33"
 ],
 "C27": [
  "cl1292_dense118_identity\\GAPS_CL1292.tsv",
  "e3c89018499c5469baf2f00049eac8ebdcb49ce4a9ada7d2e0cceb2e6902bd16"
 ],
 "C12": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_subset118\\code\\subset_job.sh",
  "73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a"
 ],
 "C24": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1153_export\\code\\verify_first30.py",
  "5a1deb3be5a0046dc1577f1f75887b9d4914a692ad5ae233175148cd9899bfb6"
 ],
 "C08": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\analysis_spec\\DISPATCH_WOMD_NDPNET_DENSETNT_ANALYSIS.md",
  "452fcfb1210251521bf35f5c7c1afcddd49734bee427623aaa52863b0b4f9967"
 ],
 "C10": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1272_118_total01",
  "24004e490cd4774784dce51443ed99ba60d006a3d4a976cc11a1777229573985"
 ],
 "C20": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\receipts_cl1091\\LEDGER_DIGESTS_CL1091.tsv",
  "16ab328cec8df519b368c20b6b36f01a37e011c78cbbaab01de2edcf23c3f712"
 ],
 "C33": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1148_collect_01",
  "fe3095a87c84708de70ff88c52092cf266e15825c79c22b3f25a3a39384174a2"
 ],
 "C42": [
  "cl1280_environment_evidence\\DRAFT_CL1280_DENSE_SINGLE_SOURCE.md",
  "e8f25cca140755471e40cfad37deca394a517eb94b5e30b2fb9814d81654dba5"
 ],
 "C07": [
  "cl275_noise_controls_v0_2\\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md",
  "ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89"
 ],
 "C32": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1148_ctrain\\DELIVERY_CL1148_CTRAIN_FINAL_20261214.md",
  "aa03e25d9a3b8f090ea8ad05862e4cac6bf74053d33194aa7abdabc561f379cf"
 ],
 "C26": [
  "cl1292_dense118_identity\\REPORT_CL1292_118_IDENTITY.md",
  "fa69102e4c6d8bb3a7bceb1a0ce83e33bd72b216a9cbbd324f457ad02ac93946"
 ],
 "C35": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\codex118_20261215020052",
  "9d9e2e5c7987aaa4fd8bee1bad92225262371a13cccd1fa363199aa6ba355409"
 ],
 "C43": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_after06\\code\\compare_main_133.py",
  "6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334"
 ],
 "C05": [
  "cl1202_proposal_dense_noise_baseline_118\\GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md",
  "b8a264ec63f331eb5fd539caecc6f646fd3e81df6f0d7aec8882fff19dd05788"
 ],
 "C41": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\codex118_20261215024109",
  "0c39f51bd149314962a2d4192df424db2c04c92a07844aa2f6a0da68da079b28"
 ],
 "C91": [
  "cl1203_keyan9_scheduling_and_receipts\\research-core.md",
  "2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
 ],
 "C92": [
  "cl1203_keyan9_scheduling_and_receipts\\research-analysis.md",
  "c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
 ],
 "C40": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1175_armed_main_03",
  "0bc3a09ccc7f8d7fa756e628c3cecfea07b1e3053ae18c8b14e848df8c3d7b02"
 ],
 "C39": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_subset118\\DELIVERY_CL1187_118_SUBSET_01M_PACKAGE_20261214.md",
  "b068101fb9b25af34020bcb9464725c229385176877a830a2be02fc6eb892d6b"
 ],
 "C37": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_n2zero118\\DELIVERY_CL1187_118_ZERO_N2_PACKAGE_20261214.md",
  "73c59e958e759e50903931c350653aa10f0fd2f0f236f0fc0e79e17c1b1ccad9"
 ],
 "C13": [
  "cl1274_118_priority\\REPORT_CL1274_MAIN118_START_r3.md",
  "7c31b98d2b5795f1b60935a4f11de9009b07f6e6e5aadcdc4381870174a14dce"
 ],
 "C17": [
  "cl1278_cross_environment_review\\INTERVALS_CL1278.tsv",
  "5c138a6d9ed67959f271bb093525f0070df0bb64a150c03eef52436f8c71352d"
 ],
 "C15": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_n1zero118\\DELIVERY_CL1077_DENSE_N1ZERO_118_20261214.md",
  "adb621f07dc843387e2d134e288a4e2058181a56ce9288383f4139e4cfb82914"
 ],
 "C31": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_x118\\records\\fetch133_rows_01.txt",
  "b60779d7a2aa6c9fd707b8be84239f6dd724c6e6b9d72938fa09c0c016f2f183"
 ],
 "C06": [
  "cl428_womd_addendum04_freeze\\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md",
  "73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff"
 ],
 "C25": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\n0_ledger_r4.py",
  "b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461"
 ],
 "C16": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_n1zero118\\TOTALS_CL1077_01.txt",
  "40494d4aeba881644d2fe87193e0ea13b0e9726df78434a260bb71ecf7935a07"
 ],
 "C30": [
  "cl1278_cross_environment_review\\ENV_CL1278_r2.tsv",
  "867c95cadd2bc6a0aa2bcd18828f80c8f69425bba8e5daa9161cfe2eb87b00d2"
 ],
 "C36": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\codex118_20261215024151",
  "fc7c1c8b80665a8444c1540cf9a602e0a46ff873b62f3f18afbd31e6b0767f51"
 ],
 "C21": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1153_export\\DELIVERY_CL1153_CL1156_DENSETNT_DERIVED_20261214.md",
  "9dcb0763d658c5a4a63307c3e3beb246a169df354c95dd75384c293f2e849994"
 ],
 "C22": [
  "cl436_womd_reader_implementation\\k31_cl1027\\cl1157_arrival\\REPORT_CL1157_r2.md",
  "6695066d91b873a535f7210133ee09c7b0877014ffa626a10e61ba041337902d"
 ],
 "C04": [
  "cl436_womd_reader_implementation\\k31_cl1027\\cl1257_main\\REPORT_CL1257_r3.md",
  "bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078"
 ],
 "C19": [
  "cl1280_environment_evidence\\DENSE_CL1280_COST.tsv",
  "03ebd7d1f5ffe3399da34ee9e25b6ad8869e11f04c840e766cdcc9689e36b5e6"
 ],
 "C38": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_subset118\\outputs\\NUMBERS_TIME_02.txt",
  "5bf7120d592558ba20371dc35805511822c95a26baa60b50b9548762d623ed90"
 ],
 "C02": [
  "cl1205_dense_noise_118_conditional_ruling\\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md",
  "6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d"
 ]
}
lines={}
for k,(rel,h) in refs.items():
    raw=(here.parent/rel).read_bytes()
    assert sha256(raw).hexdigest()==h,k
    lines[int(k[1:])]=raw.decode("utf-8-sig").splitlines()
def line(i,n):
    return lines[i][n-1]
def table(i):
    return list(csv.DictReader(lines[i],delimiter="\t"))
def emit(name,rows):
    with (here/name).open("x",encoding="utf8",newline="") as f:
        csv.writer(f,delimiter="\t",lineterminator="\n").writerows(rows)
emit("SOURCES_CL1297_r2.tsv",[["id","path","sha256"]]+[[k,str(here.parent/r),h] for k,(r,h) in sorted(refs.items())])
a,g,lk,source,hist=map(table,[18,27,28,20,17])
assert len(a)==len(hist)==len(source)==3 and len(g)==len(lk)==36
assert [x["attempt"] for x in g]==[x["attempt"] for x in lk]
assert all(x["matching_header_and_receipt"]=="yes" and x["actual_loaded_python_torch_numpy_cuda_cudnn"]=="unrecorded" for x in g)
tot=lambda field:sum(int(x[field]) for x in a)
rows=[["seed","N","shards118","device_shard_map_assigned","actual_loaded_chain","over_1mm","winner_changed","A_lo_mm","A_hi_mm","W_lo_mm","W_hi_mm","N1_exact_118","N1_over_vs133","N2_exact_118","evidence"]]
for i,(seed,y,src) in enumerate(zip(a,hist,source)):
    n=seed["seed"]
    z=[x for x in g if x["seed"]==n]
    assert len(z)==12 and n==src["seed"] and n.endswith(y["seed"])
    assert sum(int(x["actions"]) for x in z)==int(src["rows"])==int(y["N"])==int(seed["actions"])
    assert src["host"]=="133" and seed["over_rows"]==y["listed"]
    assert {x["checkpoint_sha256"] for x in lk if x["attempt"][:8]==n}=={src["checkpoint_sha256"]}
    mapped=" / ".join("GPU"+v+" "+",".join(x["shard"] for x in z if x["scheduled_slot"]==v) for v in ("0","1"))
    n1=line(16,i+1).split()
    n2=int(re.search(r": (\d+)",line(10,17+7*i)).group(1))
    assert int(n1[11])==int(seed["R"]) and n2==int(seed["actions"])-int(seed["O"])
    rows.append([n,seed["actions"],len(z),mapped,"0/12",seed["over_rows"],seed["winner_changes"],y["all_lo_mm"],y["all_hi_mm"],y["scenario_mean_max_top_lo_mm"],y["scenario_mean_max_top_hi_mm"],n1[11],n1[14],n2,f"C17,C18,C20:{i+2} C16:{i+1} C10:{16+i*7}-{21+i*7} C27,C28:{2+i*12}-{13+i*12}"])
emit("OBS_CL1297_r2.tsv",rows)
env=[
["A主",line(30,31).split("\t")[3]+" RTX5090 物理卡逐进程未证",line(31,28).split(" /")[0]+" "+line(31,28).split("__init__.py ")[1],"现场值或复放，非原进程证明","C14:103-109 C20:2-4 C30:31-36 C31:28"],
["A噪","118 RTX4090×2，片位见OBS，仅承认调度","N1零幅 "+line(29,10).split("{'")[1].split("'}")[0],"仅N1零幅版本有记录，主账、其他臂实际链未证","C15:45-51 C26:13-29 C27:2-37 C29:10-12 C30:31-36 C12:1-5"],
["B","118 RTX4090×2 提案，固定分片到同一物理卡","候选 "+line(29,10).split("{'")[1].split("'}")[0],"未锁定。须补逐进程解释器、扩展、驱动、卡位、标志与批证据","C26:13-29 C29:10-12 C12:1-4 C01:91-101"]]
metrics=[]
def add(group,items,arms,anchor,reading,risk):
    for item in items.split('|'): metrics.append((group,item,arms,anchor,reading,risk))
add(0,"Top1 ADE|minADE@6|CV可用性|H_cv|Δ_W|E6联合带","S0六路 / 同场景历史CV或自身统计","25-31,37-38,59-62","原生水平、与CV差及判读尺度","需按终态支持重算，跨环境不可共用Δ或门结果")
add(0,"H|H_nat|Hdel|Hdelall|Hcomb|均匀替换|g_a|次序分解|D|U1|U32|Uall|O|边界交换","S0 / 本颗菜单或内部六路","37-41,55,71,77","事后机会与菜单、次序、候选数控制","不是实际可获收益，不以首选不变代替轨迹一致")
add(0,"G_direct|P_del|G_rank|W1|W2|W4|W2权重6|W4权重6","逐项见策略列","29-31,37-46,56-62,70","折外策略差。权重6单独拟合","W2含拟合和选择，不能解释为纯执行器效应")
add(0,"C|CG|N1到N5校正|S_donor|M1|M2|N6-1se","各自门后输出 / C-eval或登记参照","45-49","控制与敏感性","校正臂N1、N2不等于加噪臂")
add(0,"E9|E10原生|Lloss|Kcert|投影符号S6","本颗残差或删除菜单 / 登记供体、CV或符号参照","63-64,74-75","安慰剂、方向和残差描述","需相应供体、分层支持及已签用途")
add(0,"W3|E10训练校正","118训练表施于133 S0 / 133 S0","42,58,64,115,119","训练校正或残差描述","红：纠偏来源异机，先统一校正源")
add(0,"K3a六方向|T_B主读","源颗选物理动作 / 目标颗同键","72-73","跨种子同键迁移","需两入向完整，缺项不以零代替")
add(0,"K1同输入重复","原输入 / 同输入重复","70","只限已证重复层次","47例非全域，不能替代登记覆盖。C44")
add(1,"R|V","零幅N1或N1b / 本机S0；零幅N2 / 本机动作","70-71,102","数值门","不代表正幅效果。N1b共用须证明同输入、装批、存取")
add(1,"H̄噪声基线|P|ρ|ρ_b|P与H相关|候选对齐噪声","118 N1、N1b / 118 S0、H̄或H","71,102-103","噪声与搜索对照","若与主读U32跨环境只可并列，不做差异推论")
add(1,"N2赢家保留比|H̄′/H̄|T_B噪声基线|S_B|T′|S′","118 N2、原赢家 / 同机原账和迁移","71-73,102-103","0.01与0.1 m重测，前者描述","T须按118重算。完整性停线按K3b，原始T1主读不替代")
add(1,"N1曲线|N1b曲线","三档正幅 / 118 S0","102-104","T4仅展示","不替代T3门槛")
add(1,"两机H̄差|两机T差|改分母ρ","118 / 133","71-73,103","跨机复现描述，另签","红：有意异机，禁止充作主读或噪声效应")
strat={"W1":"S / C-eval","W2":"S / N6","W4":"N6 / C-eval","G_direct":"G_direct / S0","P_del":"P_del / S0","G_rank":"G_rank / S0"}
strat.update({
"minADE@6":"原生六条各取整轨误差再取最小值",
"Top1 ADE":"S0原首选 / 同场景未来",
"CV可用性":"S0原首选 / 历史匀速外推",
"H":"S0 / 最优替换或不出手",
"H_nat":"S0首选 / 整条最优原生模态",
"Hdel":"S0 / 可替换窗的合法删除",
"Hdelall":"S0 / 全部物理删除",
"Hcomb":"S0 / 联合菜单",
"均匀替换":"S0 / 窗内等权R",
"次序分解":"相同删除键的S0、O、R，事后与策略分列",
"E9":"本颗真实残差 / 同速层供体及旋转、反号对照",
"E10原生":"S0 / CV在1、2、3秒的有向残差",
"Lloss":"S0 / 删除，负投影子群",
"Kcert":"S0 / 删除，绝对投影子群",
"V":"零幅N2 / 本机同键所有动作（不含O）",
"R":"零幅N1、N1b / 本机S0",
"T_B噪声基线":"118各颗原赢家 / 118另两颗同键",
"P":"118 N1 / 118 S0",
"ρ":"118 N1收益 / 118 H̄",
"ρ_b":"118 N1b收益 / 118 H̄",
"H̄′/H̄":"118 N2新机会 / 118原机会",
"两机H̄差":"118原机会 / 133原机会",
"两机T差":"118原迁移 / 133原迁移",
"改分母ρ":"118 N1收益 / 133 H̄" })
out=[["案","种子","读数","两侧来源","主机与构建","软件版本及记录范围","精度","摆放","环境一致性及补救","获准且通过后可解释","限制","R3行号","其他来源"]]
for gr,item,arms,anchor,reading,risk in metrics:
    for j in [gr,2]:
        if j==2 and item.startswith(("两机","改分母")):continue
        name,site,version,evidence,refs_=env[j]
        policy=strat.get(item.split("权重")[0],arms)
        if j==2:
            policy=policy.replace("133","118")
            risk=risk.replace("红：纠偏来源异机，先统一校正源","重制118训练表").replace("47例非全域，不能替代登记覆盖。C44","按登记重新验证")
        if item.startswith(("两机","改分母")):
            site+=" vs "+env[0][1];version+=" vs "+env[0][2];refs_+=" "+env[0][4]
        extra=""
        if item in ("W3","E10训练校正") and j==0:
            site+="，训练表118 GPU0"; version+="，训练进程版本未证";extra=" C32:17-24,41-45 C33:27-37 C03:115"
        if j==0 and item.startswith("K1"):extra+=" C44:9-30"
        if gr==1: extra+=" C02:27 C05:34-42 C06:209-211 C07:19-22"
        out.append([name,"06/07/08各自及登记联合支持",item,policy,site,version,"输入FP32，有效精度及TF32未证" if j<2 else "FP32输入，待固定实际精度、TF32、确定性","单动作行0，训练校正、读者实际摆放未证" if j<2 else "固定单动作行0，训练及读者另绑",evidence+"。"+("补原进程证据，否则按B同位重做" if j<2 else "只接受两臂同位记录。原脚本卡位不直接沿用"),reading,risk,"C03:"+anchor,refs_+extra+" C04:11-21,32-40"])
emit("ENV_CL1297_r2.tsv",out)

def duration(i,a,j,b):
    return (datetime.fromisoformat(line(j,b).split()[0])-datetime.fromisoformat(line(i,a).split()[0])).total_seconds()/3600
main=duration(40,17,41,17)
train=duration(33,32,33,36)
r=float(line(16,4).split()[-1])
v0=duration(35,39,10,10)
v1=duration(36,40,10,11)
count=tot("actions")
ns=tot("R")
nv=count-tot("O")
rate=float(re.search(r"one process ([\d.]+)",line(38,1)).group(1))
sub=2*(ns+nv)
curves=6*ns
assert all(f"{v//3:,}" in line(3,102) for v in (sub,curves))
t=sub*rate/4/3600
u=curves*rate/4/3600
sub_raw=sub*2928 + ns*32*176
curve_raw=curves*2928+(curves//2)*32*176
cost=[["路径","三颗覆盖","卡时推算","理想顺排小时","新增字节或说明","推导及不确定性","证据"]]
def item(label,n,h,wall,b,note,ln):
    def fmt(x):return f"{x:.3f}" if isinstance(x,float) else x
    cost.append([label,n,fmt(h),fmt(wall),b,note,ln])
item("A 保留现账","现有主账+R9+零幅",0,0,0,"仅保留，未含补证、K6和原计划正幅","C02:27 C04:11 C15:14 C10:10-35")
item("A 仅训练校正异机补救","133需另批，三颗训练SDC",train,train,"待测","用118单卡起止作代理。133训练输入未核准，不能保证同速","C32:39-45 C33:32-36")
item("B 118主账60",count,main*2,main,f"裸载荷 {count*5808}；按133库容量 {sum(int(s['ledger_bytes']) for s in source)}","118两卡原30帧JOB跨度×2，新增后30帧写入未计。118旧库共%d B，纯坐标增加%d B"%(tot("file_bytes"),tot("extra_xy60_bytes")),"C40:17 C41:17 C20:2-4 C18:2-4 C23:58-71")
item("B 训练校正",110562,train,train,"表及数组待测","历史118单卡重放量级。须另签训练侧范围，非模型重训","C32:17-24,39-45 C33:32-36")
item("B R9、回读、A1-5和S0/F0",count,0,float(line(19,8).split()[1])/60,tot("R9_bytes"),"单份R9；每多一副本再计一次。沿用旧转运核验时间，已含旧导出，另加新源适配、验证，不保速度","C19:6-8 C21:40-43 C22:15 C04:11")
item("A/B K6","最终读者、独立计算、破坏对照、故障、联合","CPU候选","未知","未知","两案都欠，不可用已做的局部对照折算","C03:76 C04:32-40")
item("B R零幅",ns,r,r/2,29752688640,"历史N1卡时÷2。N1b仅在相同零输入、摆放及存储时共用，否则追加同量","C15:45-51 C16:1-4 C07:19")
item("B V零幅",nv,v0+v1,max(v0,v1),"相同省行，预留日志和差异","各卡首片至结束差求和，含等待。墙钟列假设同时开","C35:39 C36:40 C10:10-35 C37:25-28")
item("B 读数正幅",sub,t*2,t,f"已估约{3*79.8:.1f} GB；不压缩数值下界 {sub_raw}","N1,N1b 0.1及N2两档。行数×单进程秒/4。除轨迹+分数外，N1/N1b每对抽取32对象，每对象8+21×2×4 B。不含N2位移、键及库开销","C03:71,102 C38:1 C39:28,64 C25:32-36,491-494 C12:1-4")
item("B 展示曲线",curves,u*2,u,f"不压缩数值下界 {curve_raw}","N1、N1b各3档，同上。原本也要做，尚未做的部分不重复计为新增","C03:71,102-104 C38:1 C25:32-36,491-494")
for title,stop in [("B 主账及训练校正",1),("B 含零幅及读数正幅",2),("B 再含展示曲线",3)]:
    h=main*2+train+(r+v0+v1+2*t if stop>=2 else 0)+(2*u if stop==3 else 0)
    wall=main+train+(r/2+max(v0,v1)+t if stop>=2 else 0)+(u if stop==3 else 0)
    item(title,"全新生成预算",h,wall,"各分项另计","双卡按阶段顺排、训练校正单卡。非净新增，未含排队、CPU、I/O增量、重测及实测失败","上列B分项")
emit("COST_CL1297_r2.tsv",cost)
