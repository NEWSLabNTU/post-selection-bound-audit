# SkillFormer + Wayformer fixed-budget validation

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
