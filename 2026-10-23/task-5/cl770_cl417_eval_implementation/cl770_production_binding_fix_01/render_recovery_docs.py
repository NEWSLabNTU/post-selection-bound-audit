# coding: utf-8
"""Carry forward the complete reviewed scientific documents and append R1 details."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREV = ROOT.parent / "cl770_production_binding_prep_01"
OUT = "cl770_cl417_eval_implementation/cl770_production_binding_fix_01/"
REVIEW = "cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/"
LOCK = "85c0558283dfd47e3bd98547db2963030ac35d980478693d94e18aac145ef13a"
DRIVER = "1f7e5400d458e1794ef3b679d0890f43aab02383011c6d25ca3e05a937ab0f3b"
FORM = "cl770_cl417_eval_implementation/cl770_production_binding_prep_01/"

SECTIONS = {
    "DESIGN": """
## 9. 评分后恢复的工程边界

一次 scoring 所产生的原评分、store、T6 与已花记录是恢复的原始观测。转换错误及残留目录保留，受审离线恢复在同臂持久化输入上重做转换与对账。恢复结果先供独立复审；正式链的 seal、首对盲态追加位、逐 Q 终局和 P6 仍由原证明约束。该工程修复沿原已签科学口径。[C93][C94][C95][N01]
""",
    "WALK": """
## 6. R1 修订后的失败与重入

§5 正常路径仍以两臂身份、用途、阶段回执和同臂对账为准。下列步骤适用于已成功评分并持久化、随后转换出错的单臂。受信发起方另行绑定离线操作 SHA。[C93][C94][C95][N01]

| 时序 | 生产者与消费者 | 可审原件、范围与停止点 |
|---|---|---|
| 1 原失败 | 原 `production_entry.py` 的 scoring worker 通过 `Producer.stage` 留评分、store 与 T6，再进入 reconcile。 | 转换例外留下 stage `process.json` 和 stdout/stderr、失败目录，父进程关闭回执与原进程 PID 对应。没有成功 reconcile receipt。 |
| 2 授权离线 | 用新 operation id 经过同一 `work→process→phase_config→run_arm→producer_pins`。 | 只有被点名臂的缺失 reconcile 收据在离线收集时暂不读取。前四成功收据、同一评分的失败、已关闭进程、流、同一原评分/store 与固定登记均绑定。任何证据不符在转换前拒绝。[C93][C94][C95] |
| 3 离线转换 | `formal_recovery.recover` 再查原收据和键，使用已存 raw score、store、cache 和已批准特征调用原 `convert_and_reconcile`。 | 本步写该新操作下的 `offline_slice` 和 `recovery_review.json`。默认无 H5 访问或登记写入途径。原失败目录、源文件、正式阶段回执与已花记录继续保留。 |
| 4 恢复产物可审 | 独立审查方核 `recovery_review.json`、其绑定的转换输出、故障记录和原始同臂证据。 | 若只批准恢复产物，状态为可审，未进入正式链。丢失或损坏的原证据不能由该产物补造。 |
| 5 正式链可消费 | 只有后续独立签批的入链操作才能让正规的 reconcile、seal 消费经复审结果，且保留原 T6、失败现场和恢复来源。 | 本版本不发这种入链操作。正式 `producer_pins` 严格收取原链；`complete_pair` 要求双方正式验证。失败段缺收据不能产生追加位。[C93][C95] |
| 6 最终可发布 | 原 terminal 与 P6 最末写者的签认。 | 真实正式结果及退出回执齐备后才有最终发布资格。离线操作的 PASS 仍是处置状态。 |

本机只诊断确定性控制路径。241 的完整入口、原生数值无故障场景及独立故障重入另用目标计划绑定。现场脚本不改变正式运行的主代码，受控故障只在试验生成范围的初次评分子进程中验证。[C93][C94][C95][C96][N01]
""",
    "EVIDENCE": """
## 5. 恢复证据与后续消费者

| 证据 | 生产者及采集时点 | 验证和消费者 |
|---|---|---|
| 同阶段身份、输入与成功前缀 | 原生产者在 identity、F3、scoring 与 T6 逐次持久化。 | 独立复审签入恢复的 `prefix_receipts`。恢复走原 evidence 验证和时间、来源链。 |
| 失败目录及实际写入者 | 初次转换故障时原 `Producer.stage` 写失败 `process.json` 和私有流；父进程最后写退出回执与流摘要。 | `failure_files` 精确绑定六件。核相同工作者、同一前置 T6、源码、同臂且无成功转换或 seal。 |
| 注册用途及实际消费 | 原固定登记根的 `claim.json`、`execution_started.json`、`score_store_completed.json`。scoring 关闭 H5 后的正式阶段引用 `truth_closed.json`。 | 核原 arm/seed/native run/checkpoint、同一 scoring 授权、输出根及消耗状态。换根或相关回执变化拒绝。 |
| 原评分与 store | actions/windows/SUMMARY、`store.npz`、两份持久化 JSON 均在故障前写就。 | 恢复的六个文件 pin、正式评分回执、登记完成记录互核；原生转换保留其普通数值检查。 |
| 离线审查包 | 新操作产出 `offline_slice` 和 `recovery_review.json`。记录输入、失败、登记证据和新结果摘要。 | 先交独立复审。该包明确 `formal_consumable=false` 与 `publishable=false`。获另件授权的正式 reconcile/封存入口是下一位可能消费者，正式 decision/terminal 继续查双臂原链。 |

本轮确证的是本机生成结构的控制流、旧失败链与保存摘要。实际生产环境、数值和新源锁的目标首次执行仍待签批。[C93][C94][C95][C96][N01]
""",
    "ACCEPTANCE": """
## R1 的目标预验收

原五项性质继续作为完整现场计划。新增的每一行以同一个目标驱动、生产入口和源码锁为准，涵盖入口和初次失败后的重入，首次发包前须把本计划与生成输入、各阶段操作和输出域一并核 SHA。当前这些是 241 待审草稿。[C93][C94][C95][C96][N01]

| 验收性质 | 执行和期望来源 | 正例 | 单前提反例 |
|---|---|---|---|
| 原评分成功路径和 post-score 重入 | `target_recovery_cases.py` 的 `healthy_score`、`seed_failure`、`recover`，随后运行最终源码中的 `production_entry.py`。期望取补充性质、原 stage 回执生产与原转换接口。[C93][C95][C96] | 健康生成路径完成原生 score/store/T6/reconcile/seal；独立生成的匹配场景跑原入口父子，评分持久化后在转换调用点引入单次受控失败。之后用未经替换的最终入口恢复，原转换通过。 | 对同一失败夹具只更改失败记录的前置 T6 引用。公共前置路径仍走到，恢复拒绝。 |
| 入口确认原身份与固定登记 | 同一驱动的 `bad_identity`、`bad_persisted`、`bad_consumption`。期望取原评分/store schema 与 `AccessLedger` 持久消费规则。[C93][C95][C96] | 评分前四件、失败 writer/私有流、原评分/store 的六件和原 registry 三件逐一保全且摘要相同。 | 各自用独立隔离副本，只改 arm、store 摘要、或原 spent 状态一个字段。分别拒绝，恢复目标根无结果，登记计数不变。 |
| 独立三状态 | `recover`、`decision_after_recovery`、`release_after_recovery` 走最终入口。期望为旧 WALK 的输出交复审及原 seal/P6 消费序。[C93][C94][C95][C96] | 独立恢复产物可读、正式链不消费、无最终发布。完整健康链后另核完整 seal、原盲态入口与最后写者。 | 有同样的离线产物，只拿掉原正式 reconcile 成功回执；独立 decision 或最终关闭操作必须拒绝。 |
| 读域与原件保护 | `target_recovery_cases.py` 预读绑定与事后比对，只在 `TARGET_FIXTURE_CONTRACT.json` 指定的生成路径执行，仍使用各阶段独立批准。 [C93][C95][C96] | 生成环境中一次评分消费只新增原 scoring 凭据，带故障的原件保留，恢复无新增 claim。保存环境、父子出处、路径、fault 标志、原始公开状态及文件摘要。 | 只换一个保存文件的摘要，或只用相同内容的另一输出根文件；拒绝并保留原件。 |

目标驱动的 `seed_failure` 将生成评分子进程的转换调用换成一次固定错误，前提是同一真实子进程已写原生评分与 T6。此替换只用于造故障，重入及正常路径均不替换模型状态、转换、守卫、公共前置路径或批准逻辑。收到目标专项签批后，先核生成素材与既有受审合成来源，准备健康和故障两份隔离根。每次发包均冻结目标操作原件，初次评分与恢复的中间原始证据取得后再发下一份恢复签认。独立负例用各自生成副本。测试驱动待目标静态复核和首次运行，本轮 241 暂无新回执。[C93][C95][C96][N01]
""",
}

NAMES = {
    "DESIGN": ("DESIGN_CL417_PRODUCTION_BINDING_DRAFT.md", "DESIGN_CL417_PRODUCTION_RECOVERY_DRAFT.md", "5a3a4acbeab4414ba156e96820a61924254952654a73e4cd3355c6fd5428aecf"),
    "WALK": ("WALK_CL417_PRODUCTION_BINDING_DRAFT.md", "WALK_CL417_PRODUCTION_RECOVERY_DRAFT.md", "68f34c256be5dcdb437015f34ff0feb40e887234491b3a49a88b0fa4d99966ef"),
    "EVIDENCE": ("EVIDENCE_CL417_PRODUCTION_BINDING_DRAFT.md", "EVIDENCE_CL417_PRODUCTION_RECOVERY_DRAFT.md", "278c077967e84b8f255a042ecfd316ebb68c1759165f36d6c405ce2e5b3ff518"),
    "ACCEPTANCE": ("ACCEPTANCE_PLAN_241_DRAFT.md", "ACCEPTANCE_PLAN_241_RECOVERY_DRAFT.md", "bfe0f83ae24d653c1338af6509d32d288dfa49e9c0def8ece91f2d107ac08186"),
}


def read(name, wanted):
    data = (PREV / name).read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    print(f"{name} observed={actual} expected={wanted}")
    if actual != wanted:
        raise ValueError(name)
    return data


def write(name, data):
    with (ROOT / name).open("xb") as stream:
        stream.write(data)
    print(name, hashlib.sha256(data).hexdigest())


def main():
    for section, (prior, after, expected) in NAMES.items():
        original = read(prior, expected).decode("utf-8").replace("\r\n", "\n")
        content, claims = original.split("```claims", 1)
        add = (f"C93 | sha | {REVIEW}SUPPLEMENT_CL770_PRODUCTION_RECOVERY_01.md | 9dae3d2a125f3b5322f1f5285cda42b76e9430b8ccfec9bb72cd585e09d8f897\n"
               f"C94 | sha | {REVIEW}GATE_CL770_PRODUCTION_PREP_01.md | 4e34fc592eae4a09743bb80956fac3c6c73a22e4c975a5ab8de86ec894005c23\n"
               f"C95 | sha | {OUT}PRODUCTION_SOURCE_LOCK_r3.json | {LOCK}\n"
               f"C96 | sha | {OUT}target_recovery_cases.py | {DRIVER}")
        contents = content.replace("`PRODUCTION_SOURCE_LOCK_r2.json`", "`PRODUCTION_SOURCE_LOCK_r3.json`")
        draft = contents + SECTIONS[section] + "\n```claims\n" + claims.strip().rsplit("```", 1)[0].rstrip() + "\n" + add + "\n```\n"
        write(after, draft.encode("utf-8"))
    name = "FORMAL_BINDINGS_DRAFT.json"
    schema = json.loads(read(name, "3c7f040a6169201b030d6af4c3d06d329d592e2442e533016d6feb907dd805af"))
    schema["package_source_lock_sha256"] = LOCK
    offline = schema["one_operation_per_review"]["offline_reconcile"]
    offline.update(persisted={name: None for name in ("actions", "windows", "summary", "store", "score_receipt", "store_receipt")},
                   recovery_evidence={"failed_operation_id": None, "prefix_receipts": None,
                      "failure_files": {name: None for name in ("process", "stdout", "stderr", "closed", "operation_stdout", "operation_stderr")},
                      "registry_files": {"claim": None, "started": None, "completed": None}})
    write("FORMAL_BINDINGS_RECOVERY_DRAFT.json", (json.dumps(schema, sort_keys=True, indent=2) + "\n").encode())
    write("CANDIDATE_ACCESS_CARRY_FORWARD.json", read("CANDIDATE_ACCESS_CARRY_FORWARD.json",
          "d398b7c6e084274267dce0e2378a1ec03dadefd0c623916f58676ced20fb858a"))


if __name__ == "__main__":
    main()
