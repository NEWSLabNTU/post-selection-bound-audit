# C 修正验收与结果

原 A/B 保留；仅修正 C 参考库排除方式，并并列保留旧算法、同算法修正对照及精确样本数匹配结果。5208 条记录、46 个模型上下文已核验；模型与输入哈希保持一致，risk logit 未变化。独立相同特征样本误删检查为 0，当前结果未受该去重规则影响。

下表只展示两个真实 frozen-B80 selected-dangerous case 的输入层结果；其余两个是机制探针，不能充作新增危险 Top-1 scene。数值是不同固定 checkpoint/arm/seed 上的描述性中位数，重复不能当成独立样本。

| Case | 参考库 | 旧 C distance percentile | 仅修正排除后的同算法 percentile | 修正后精确匹配 percentile | 危险 reference scenes 旧→新 |
|---|---|---:|---:|---:|---:|
| aefc75dc572356d4__0 | all_legal_actions | 7.41 | 7.41 | 7.67 | 3.00→3.00 |
| aefc75dc572356d4__0 | crossfit_BTop1 | 20.86 | 20.86 | 15.11 | 0.00→0.00 |
| b7753d7b32ac5f84__0 | all_legal_actions | 56.00 | 56.00 | 56.00 | 4.00→4.00 |
| b7753d7b32ac5f84__0 | crossfit_BTop1 | 93.33 | 93.33 | 93.33 | 0.00→0.00 |

四个空间分别使用对应 checkpoint 的参考表示；只比较各层内部 percentile。高距离仅提示覆盖问题，safe/dangerous 邻域重叠仅提示判别信息可能不足；两者都不能独自证明 representation failure。C 仍是极少独立 case 的诊断，不能推出总体泛化结论。

详细记录：`C_results/paired_summary.json`、`C_results/final_audit.json`、`C_results/FEATURE_COLLISION_AUDIT.json`。D 新筛选数据不参与此诊断。