import ast
import csv
import hashlib
import json
from pathlib import Path
import shutil
import zipfile
import numpy as np

root=Path(__file__).absolute().parents[1]
package=root/'outputs/cross_backbone_validation'
results=package/'results'
def read(name): return json.loads((results/name).read_text(encoding='utf-8'))
def save(name,text): (package/name).write_text(text,encoding='utf-8')
summary=read('tables/summary.json'); models=summary['models']; rel=read('tables/relevance.json')
panel=read('panel.json'); alignment=read('audit/alignment.json')
assert read('stage_progress.json')['status']=='complete'
assert alignment['passed'] and not alignment['strict_pool_equal']
assert len(panel['scene_order'])==len(set(panel['scene_order']))==100
rows=list(csv.DictReader((results/'tables/per_scene.csv').open(encoding='utf-8-sig')))
for name in ('SF','WF'):
    r=[x for x in rows if x['model']==name]
    assert len(r)==300
    for seed in models[name]['seeds']:
        assert set(x['scene_id'] for x in r if int(x['seed'])==seed)==set(panel['scene_order'])
    assert read('audit/'+name+'_native_sanity.json')['passed']
    replay=read('audit/'+name+'_selected_native_replay.json')
    assert replay['passed'] and len(replay['rows'])==300 and not replay['actions_changed']
    assert abs(np.mean([float(x['U']) for x in r])-models[name]['mean_U'])<1e-12
assert read('audit/SF_baseline_reproduction.json')['passed']
assert read('audit/feature_provenance.json')['passed']

primary=[r for r in rel['scenes'] if r['same_candidate_membership']]
assert len(primary)==94
keys=['spearman','kendall','beneficial_jaccard','top_1_pct_action_jaccard','top_5_pct_action_jaccard','top_10_pct_action_jaccard','full_domain_oracle_incoming_jaccard','full_domain_oracle_outgoing_jaccard','shared_domain_oracle_incoming_jaccard','shared_domain_oracle_outgoing_jaccard']
rel_summary={k:dict(mean=float(np.mean([r[k] for r in primary if r[k] is not None])),defined_scenes=sum(r[k] is not None for r in primary)) for k in keys}
rel_summary['primary_headroom_counts']={k:sum(r['headroom_category']==k for r in primary) for k in rel['categories']}
rel_summary['all100_headroom_counts']={k:len(v) for k,v in rel['categories'].items()}
(results/'tables/relevance_summary94.json').write_text(json.dumps(rel_summary,indent=2),encoding='utf-8')

tail='aefc75dc572356d4__0'
tail_rows=[x for x in rows if x['model']=='WF' and x['scene_id']==tail]
tail_u=float(np.mean([float(x['U']) for x in tail_rows]))
loo=float(np.mean([float(x['U']) for x in rows if x['model']=='WF' and x['scene_id']!=tail]))
mode=read('audit/WF_tail_mode_probe.json')
assert all(x['mode_changed'] and x['top_mode']==9 for x in mode['selected'])

main_table='| 指标 | SF，K=18 | WF，K=19 |\n|---|---:|---:|\n'
for label,k,fmt,scale in [
    ('Baseline ADE (m)','baseline_ADE','.6f',1),('Selected ADE (m)','selected_ADE','.6f',1),
    ('Mean U (mm)','mean_U','+.3f',1000),('Mean E (mm)','mean_E','+.3f',1000),
    ('Relative ADE improvement (%)','relative_improvement_pct','+.3f',1),
    ('Model-conditioned single-swap oracle headroom (m)','mean_G1','.6f',1),
    ('Oracle capture (%)','capture_pct','+.3f',1),
    ('Beneficial / all scene×seed (%)','beneficial_scene_pct','.2f',1),
    ('Neutral / all scene×seed (%)','neutral_scene_pct','.2f',1),
    ('Worsened / all scene×seed (%)','worsened_scene_pct','.2f',1),
    ('Seed-mean U std (mm)','multi_seed_U_std','.3f',1000)]:
    main_table += '| '+label+' | '+' | '.join(format(models[n][k]*scale,fmt) for n in ('SF','WF'))+' |\n'
main_table+='| Conditional scene bootstrap 95% CI for U (mm) | '+' | '.join('[%.3f, %.3f]'%tuple(np.array(models[n]['conditional_scene_bootstrap_CI95_m'])*1000) for n in ('SF','WF'))+' |\n'
fold_table='| Outer fold | SF mean U (mm) | WF mean U (mm) |\n|---|---:|---:|\n'
for f in range(5):fold_table += '| %d | %+.3f | %+.3f |\n'%(f,1000*models['SF']['folds'][f]['mean_U'],1000*models['WF']['folds'][f]['mean_U'])
seed_table='| Seed | SF mean U (mm) | WF mean U (mm) |\n|---|---:|---:|\n'
for j,seed in enumerate(models['SF']['seeds']):seed_table+='| %d | %+.3f | %+.3f |\n'%(seed,1000*models['SF']['seed_mean_U'][j],1000*models['WF']['seed_mean_U'][j])

save('正式实验结果.md',f'''# 原生候选池下的 cross-backbone fixed-budget validation

2026-10-07；完整100场景、原5个outer folds、每模型3个seeds，已完成真实frozen-backbone gain evaluation、30个selector训练和600次selected-subset回放。当前184D + BCE2RankNet在SF上观察到正收益，WF上三个seed均为负；第一阶段尚未达到“两个backbone均稳定改善”。

## 正式协议

SF使用自己的原生candidate pool与K=18，WF使用自己的原生candidate pool与K=19；主实验全部100场景，不删除6个成员不同场景，不用SF快照替换WF、不重编号track-index。相同tokens、anchor、scene ordering、outer/inner splits；native pool差异只影响跨模型action分析范围。alignment gate只阻止scene/target/原生baseline错误，不阻止跨模型candidate成员差异。

主J为原模型评分最高的一条ego轨迹的XY ADE，3秒30帧。每个模型只与自己的native Distance Top-K比较；本表不是SF/WF绝对ADE能力比较，也不是WF README的minADE@6复现。WF同checkpoint、同panel原生输出与adapter逐场景相同；旧WF evaluation的完整cohort/metric未绑定，不能声称数值复现旧报告。

共33,624个SF合法swaps与33,497个WF合法swaps。SF复用自己已冻结、hash锁定的exact gain缓存，100场景baseline及每scene端点/最佳/最差action回放通过；本轮没有重新穷举SF。WF全部重新计算自身的J/D/G1，无SF标签复用。WF batch8与singleton最大ADE差1.723e-6m；600个最终选择原生singleton回放通过，最大SF误差0、WF误差1.300e-6m。

保持LayerNorm184→64→SiLU→32→SiLU→1，loss=2*BCE+RankNet，AdamW lr1e-3、WD1e-4、100 full-batch updates、clip5、每scene每update采512 pairs、EPS=1e-5m；两模型相同seeds/CPU scorer runtime。只用LayerNorm，不拟合跨fold z-score。不把loss称为no-op loss。

feature实际184列保持原源码：rank5 + history-pair64 + baseline-context19 + current-pair32 + future-pair64。共有actor按track token复用原cross-fit冻结future16；原scene motion conditioning保持固定。WF-only共94个actor全为pedestrian，使用原实现已有的observable CV fallback，不新增特征。若出现原生新增skill-eligible vehicle，程序会停止并要求其冻结motion推理。future GT只用于最终J，不进入predict/feature图。协议与GT隔离检查通过；该结果仍是有cross-fit冻结motion前端的离线验证。

## 主结果

{main_table}
各模型描述比例按100场景×3个seed的300条OOF决策计算；不把它们当成300个独立场景。U=J0−Jselected；swap时E=U−该模型该scene所有合法swap的mean D，no-op时E=0。相对改善=meanU/meanJ0，capture=meanU/meanG1；负capture保留原符号。

{seed_table}
{fold_table}
SF seed20261006复现U=+0.008164159m、E=+0.009014618m、capture=8.108%，五fold均落在历史值2e-6m容差内。SF三个seed均为正、seed平均后5/5 fold为正，但bootstrap CI跨0；WF三个seed均为负、仅1/5 fold为正。按本工程记录的稳定性口径（所有seed正、≥4/5fold正、CI下界>0），两者均不达标。

bootstrap先对同scene的3个seed求均值，再抽100个scene，5000次；CI条件于已拟合OOF模型，不覆盖重新训练不确定性。此Val100曾用于开发，结果属探索性；不能据CI声称总体WF显著退化或SF稳定提升。

## 候选池分层与WF主要失败

94个同成员scene：SF U=+4.486mm，WF U=−19.189mm。6个不同成员scene：SF U=+26.232mm，WF U=+6.361mm。因此本次WF负均值不能归因于那6个不同池scene。

WF scene `{tail}` 位于fold2、候选成员一致。三个seed的平均U={tail_u:+.6f}m。baseline ADE=0.353442m，selected ADE约3.549/3.549/3.594m；selector给这些action的分数为正，原生回放确认相同失败。该scene的G1=0.149847m，存在改善action。

只读mode诊断确认Top-1由query/mode 3切换到9；baseline top-two logit margin约0.050，selected约0.085–0.091。selected best-of-all-modes ADE仍约0.215–0.229m。这支持“该scene发生Top-1模式重排并选中高误差模式”的观察，不证明所有WF失败都由此引起，也不能改换主J以消除失败。

仅作事后影响诊断：去掉此scene的99场景WF meanU={loo:+.6f}m；正式100场景主结果仍为−0.017656m，不删scene、不把99-scene结果当成功结论。下一步应检查其错误action的ranking、训练域类似负尾部覆盖及score符号可靠性，再判断是否有跨模型共同failure；本阶段不增加feature或改架构。

## Cross-backbone relevance

主分析限94个成员一致scene内的共享feasible token swaps；补充分析在全部100scene取双方合法action交集，绝不按action整数index直接对齐。因为K、baseline set及原生track-index encoding不同，这是两个native系统条件下的relevance关联，不能把差异完全归因于backbone架构。

94-scene平均Spearman={rel_summary['spearman']['mean']:.6f}，平均Kendall={rel_summary['kendall']['mean']:.6f}；beneficial-action Jaccard均值={rel_summary['beneficial_jaccard']['mean']:.4f}；top1%/5%/10% action Jaccard均值分别为{rel_summary['top_1_pct_action_jaccard']['mean']:.4f}/{rel_summary['top_5_pct_action_jaccard']['mean']:.4f}/{rel_summary['top_10_pct_action_jaccard']['mean']:.4f}。这是逐scene等权平均，undefined指标从对应均值排除；完整分母见relevance_summary94.json。

以预设G1≥0.02m定义large headroom，94-scene分类为{rel_summary['primary_headroom_counts']}；100-scene分类为{rel_summary['all100_headroom_counts']}。逐sceneoracle incoming/outgoing、ties、shared/full-domain overlap与名单均已保存。平均rank agreement接近0，不代表没有scene-specific/nonlinear/rank信号；更不能声称relevance universal。本次method generality本身也尚未得到双模型正结果支持。

## 可复核交付

- `results/tables/main.csv`：主表；`per_seed.csv`、`per_fold.csv`、`per_scene.csv`：全部分解；`pool_strata.csv`：94/6分层。
- `results/tables/relevance_primary94.csv`、`relevance_per_scene.csv`、`relevance.json`：共享action与oracle分析。
- `results/audit/`：alignment、feature provenance、原生sanity、SF历史复现、600次selected回放、WF模式诊断与gain/checkpoint inventory。
- 工程ZIP：全部共享代码、原实现副本、运行配置、9项已通过测试、文档与表。
- 独立`cross_backbone_selector_results_v2.zip`：200个完整gain grids、30个ranker checkpoints、600条OOF scores/decisions、表与审计、SHA256 manifest。原始nuPlan数据、native checkpoint和cross-fit feature donor未打包，继续留在配置记录的服务器路径。

服务器工程：`/root/autodl-tmp/cross_backbone_validation_v2`；正式工作区：`/root/autodl-tmp/cross_backbone_selector_workspace_v2`。旧v1_2 strict audit保留作历史记录，当前执行状态以`results/`和本报告为准。
''')

save('README.md','''# SkillFormer + Wayformer fixed-budget validation

本工程已完成100 scenes × 5 outer folds × 3 seeds的真实验证。主协议为**各模型自己的native candidate pool内比较Distance Top-K与learned selector**：SF K18，WF K19；全部100 scene保留。跨模型成员差异不阻断gain/training，scene/target/原生baseline错误仍阻断。结果与限制见`正式实验结果.md`；完整表在`results/tables/`。

## 共享代码与接口

| 文件 | 作用 |
|---|---|
| `cross_backbone/adapters.py` | BackboneAdapter与SF/WF实现；get_candidate_pool/get_native_topk/evaluate_subset/get_K/get_scene_id；同K约束与canonical native token ordering；预测不读GT |
| `panel.py` | 锁定原100 token、精确anchor、scene ordering、outer/inner splits、源数据hash；native pool差异非阻断审计；记录94主relevance scene |
| `extract_wayformer.py` | WF原生token sidecar、cap100/历史过滤/距离排序、Top19 tensor equality；本轮使用已审计并锁定的WF原生快照 |
| `native_inputs.py` | 按token接入WF observable current-state；共有actor物理历史核对，新增actor读取观测状态 |
| `features.py` / `frontend.py` | 原rank5+history64+context19+current32+future64=184；K参数化；固定cross-fit future16按token映射，原有非vehicle CV fallback |
| `gains.py` | 自身native J0/Jswap/D/G1、out-major/in-minor action顺序；模型/checkpoint/pool分隔缓存；WF穷举33,497，SF验证并复用自身33,624 |
| `train.py` | 原SiLU MLP + 2*BCE+RankNet；完全相同训练规则；保存权重、逐scene scores、OOF决策；选择时不读heldout D |
| `report.py` | U/E、ADE、比例、G1/capture、fold/seed、scene bootstrap CI、SF历史复现、94/6分层 |
| `relevance.py` | 共享feasible token pairs；94主/100交集补充；Spearman/Kendall/beneficial/top-q/oracle/headroom |
| `sanity.py` / `tests/test_validation.py` | 原生no-op、repeat、canonical permutation、raw permutation诊断、GT隔离、K/feature/loss/cache语义测试 |
| `diagnostics/selected_native_replay.py` | 300决策/model逐一原生singleton回放；不修改actions |
| `diagnostics/wf_tail_mode_probe.py` | 当前最差WF scene的只读native mode诊断 |

`legacy/`、`legacy_core.py`、`legacy_adapter.py`为核对过的原实现副本；没有修改原SF/WF模型代码/权重，也没有新增handcrafted feature。

## 保持原selector

LayerNorm184 → Linear64 → SiLU → Linear32 → SiLU → Linear1，14,321参数。AdamW lr1e-3、WD1e-4、100full-batch updates、clip5、512 pairs/scene/update、EPS1e-5m；每scene等权，两条线共享seeds20261006/07/08与CPU scorer runtime。BASE只用LayerNorm，无跨fold统计、gain_scale或z-score。loss为BCE2RankNet，不称no-op loss。选择规则沿用原BCE2RankNet实现：最大score>0执行一次swap，否则no-op；此处不是Pure RankNet的零阈值。

future16逐actor来自原冻结cross-fit前端：六个ego-relative未来distance、六个reduction、min distance、time-to-min、max reduction、final lateral。共有actor使用相同原scene proxy，不按WF pool重新conditioning；WF-only actors本次全部pedestrian，使用原CV分支。新增skill-eligible actor会显式报错，不会静默替代。

## 在本次服务器运行

`config.server.json`记录真实路径、checkpoint和source SHA256。依赖既有nuPlan/Lightning/冻结SF motion缓存；交付ZIP不包含这些大型原资产。已锁定WF snapshots位于`wf_pools_root`，不要为了重跑重新生成或替换它们。源码/config/数据指纹变动会拒绝旧缓存，改实验应使用新的run_root并重新审计，不应绕过manifest。

```bash
cd /root/autodl-tmp/cross_backbone_validation_v2
export PYTHONPATH="$PWD/legacy:$PWD"
/root/autodl-tmp/envs/confirmation/bin/python -m unittest discover -s tests -v
bash run_validation.sh config.server.json
```

runner顺序：lock → audit → features → SF/WF sanity → SF/WF gains → SF/WF train → report → relevance。SF/WF native import分别使用独立进程，避免同名Wayformer package碰撞。默认复用已commit完整产物；新WF gains会独立计算，不读取SF D。`run_stage.py audit`只执行前五阶段，`full`执行全部阶段。

```bash
export CUBLAS_WORKSPACE_CONFIG=:4096:8
/root/autodl-tmp/envs/confirmation/bin/python diagnostics/selected_native_replay.py --model SF
/root/autodl-tmp/envs/confirmation/bin/python diagnostics/selected_native_replay.py --model WF
/root/autodl-tmp/envs/confirmation/bin/python diagnostics/wf_tail_mode_probe.py
```

也可用`python -m cross_backbone gains --config config.server.json --model WF`等单阶段入口。原生WF export入口面向已锁定scene panel；首次构造新cohort时需先准备原生sidecar及其hash，当前工程不静默重采样。

## 指标与输出

主J为Top-score single ego XY ADE，3s30frames，不是GT best-of-modes。U=J0−Jselected；swap时E=U−mean合法D，no-op E=0；relative=meanU/meanJ0，capture=meanU/meanG1。三类scene比例按EPS1e-5计算，主分母包括no-op；另报beneficial_among_swaps。

输出包含panel；audit；features/SF|WF/fold/train|test；gains/SF|WF；training/model/seed/fold/ranker.pt、scores、decisions、complete；tables。每scene action按out-major/in-minor编码，缓存保存out_tokens/in_tokens；relevance只按真实token pairs求交，不直接匹配数字action index。

bootstrap先平均同scene seeds，再重采100个scene，不把300条OOF当300个独立scene；CI条件于已拟合模型。Val100反复开发，仍属exploratory。两模型均有效也不证明relevance universal。

根目录旧alignment_audit.json、enriched_alignment_audit.json、locked_panel.json等属于先前strict audit，保留作追溯；**正式状态以results/为准**。`result_template.csv`只是可填模板；实测表为`results/tables/main.csv`。
''')

save('VALIDATION.md','''# 工程验证与运行状态

2026-10-07：正式运行完成。旧“strict pool failed导致停止”状态已由用户批准的native-pool协议替代；主实验保留全部100scene。

- 9项语义/feature/K/loss/GT隔离/缓存tamper测试，本地与服务器均通过；源码Python3.9语法检查通过。
- RTX4090、Torch2.7.1+cu118 frozen forward；两模型scorer均CPU相同runtime。
- 100/100 scene token、精确anchor、ego/map/GT对齐；outer folds和scene ordering不变。94同成员/6不同成员均明确标记；成员差异不再阻断主实验。
- 原184D五fold全部train/test feature重建、motion cross-fit split、GT隔离通过；LayerNorm only，无fold统计泄漏。
- SF/WF各100场景native no-op、repeat forward与canonical permutation检查通过；raw permutation数值差单独记录，不改变排序协议。
- WF独立新生成33,497合法exact swaps；SF复用自身核验过的33,624 exact cache，不冒充本轮重算。WF batch/singleton最大ADE差1.723e-6m。
- 共30个ranker checkpoints（2模型×3seed×5fold），每模型300条OOF scores/decisions。checkpoint reload scores一致，选择不读test gains。
- SF历史seed U=+0.008164159m，各fold复现通过；300 SF+300 WF最终selected native singleton回放通过，最大误差分别0和1.300e-6m。
- 原生pool分层、fold/seed/scene、E/G1/capture、scene bootstrap、94主relevance与100共享交集补充全部完成。
- WF最差同成员scene的只读诊断发现Top-1 mode3→9重排；未删除scene，未替换主指标。

实测结论：SF三seed meanU=+0.005790885m，WF=−0.017655937m；两者conditional CI都跨0，尚不能声称双模型稳定改善。完整数值见正式实验结果.md。

主J和旧WF报告minADE@6不同，旧evaluation的完整tokens/metric未绑定；已确认当前同panel/checkpoint原生baseline parity，未声称复现旧公开报告。

服务器工程`/root/autodl-tmp/cross_backbone_validation_v2`，正式工作区`/root/autodl-tmp/cross_backbone_selector_workspace_v2`；原project/checkpoint均未修改。旧v1_2目录及根目录strict audit为历史记录。配置、sources、cache、模型均有身份hash；独立实测产物ZIP带逐文件SHA256 manifest。
''')

audit_doc=(package/'场景与候选对齐审计.md').read_text(encoding='utf-8')
audit_doc=audit_doc[:audit_doc.index('## 当前执行边界')]+'''## 当前执行边界：native-pool协议已完成

按用户最新指示，主比较是每个模型内部native Distance Top-K vs learned selector；candidate membership/track-index差异是记录项，不作为跨模型主实验的停止条件。SF使用SF原生pool，WF使用WF原生pool；全部100scene均保留。

当前`results/audit/alignment.json`为passed=true、strict_pool_equal=false，replacement_scenes=0。严格scene/target/原生baseline正确性检查仍保留。跨模型action relevance主分析限94个同成员scene内共享feasible token pairs，另对100scene共享feasible交集补充分析。

正式训练和评估已完成。WF同成员94scene U=−19.189mm、不同成员6scene U=+6.361mm；SF分别+4.486mm、+26.232mm。差异审计保留，不剔除scene、不重编号track-index，不将本结果表述为严格同池/同编码控制实验。94集合仍有原生encoding与K差异，相关性不能仅归因于backbone架构。

完整正式逐scene记录在`results/audit/alignment.json`与`results/panel.json`；原`alignment_audit.json`、`enriched_alignment_audit.json`、`WF_scene_export_audit.json`、`locked_panel.json`作为早期审计保留。运行与结论以正式实验结果.md为准。
'''
save('场景与候选对齐审计.md',audit_doc)

save('run_validation.sh','''#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
validation_python=/root/autodl-tmp/envs/confirmation/bin/python
validation_config=${1:-config.server.json}
"$validation_python" -u run_stage.py full --config "$validation_config"
''')
save('result_template.csv','''backbone,K,unique_scenes,seeds,baseline_ADE,selected_ADE,mean_U,mean_E,relative_improvement_pct,beneficial_scene_pct,neutral_scene_pct,worsened_scene_pct,mean_G1,capture_pct,multi_seed_U_std,conditional_scene_bootstrap_CI95_m,positive_folds,positive_seeds,status
SF,18,100,3,,,,,,,,,,,,,,,template_only_actual_results_in_results_tables_main_csv
WF,19,100,3,,,,,,,,,,,,,,,template_only_actual_results_in_results_tables_main_csv
''')
(package/'diagnostics').mkdir(exist_ok=True)
for name in ('selected_native_replay.py','wf_tail_mode_probe.py'):
    shutil.copyfile(root/'work'/name,package/'diagnostics'/name)

# Validate independent research archive, then package immutable core + refreshed documentation.
archive=root/'outputs/cross_backbone_selector_results_v2.zip'
with zipfile.ZipFile(archive) as z:
    manifest=json.loads(z.read('SHA256_MANIFEST.json'))
    for filename,expected in manifest.items(): assert hashlib.sha256(z.read(filename)).hexdigest()==expected,filename
    assert sum(x.endswith('/ranker.pt') for x in z.namelist())==30
    assert sum(x.endswith('/decisions.json') for x in z.namelist())==30
    assert sum(x.startswith('gains/') and x.endswith('.npz') for x in z.namelist())==200
for path in package.rglob('*.py'):
    if '__pycache__' not in path.parts: ast.parse(path.read_text(encoding='utf-8-sig'),feature_version=(3,9))

files=[p for p in package.rglob('*') if p.is_file() and '__pycache__' not in p.parts and not p.name.endswith(('.pyc','.partial')) and 'tmp' not in p.parts]
manifest={str(p.relative_to(package)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in files if p.name!='DELIVERY_MANIFEST.json'}
save('DELIVERY_MANIFEST.json',json.dumps(dict(files=manifest,experiment_archive_sha256=hashlib.sha256(archive.read_bytes()).hexdigest()),indent=2))
delivery=root/'outputs/cross_backbone_validation.zip'
with zipfile.ZipFile(delivery,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for p in files:
        if p.name!='DELIVERY_MANIFEST.json':z.write(p,str(p.relative_to(package)))
    z.write(package/'DELIVERY_MANIFEST.json','DELIVERY_MANIFEST.json')
print('All artifacts verified: 600 decisions, 100 scenes/model/seed, 200 gain grids, 30 checkpoints.')
print('Code/results delivery bytes:',delivery.stat().st_size,'; research artifact bytes:',archive.stat().st_size)
print('Primary94 relevance:',{k:v for k,v in rel_summary.items() if k in ('spearman','kendall','primary_headroom_counts')})
