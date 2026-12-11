# Scene-level listwise与负尾风险：执行前锁定协议

用户批准六点修正版；本轮所有训练在新服务器完成，本机仅传输、轻量校验和整理结果。2026-10-09锁定数值配置，执行跨2026-10-10；不读取本轮outer-test收益调参。

新服务器有16核CPU配额。GPU环境需下载约3.05GB，实测网络约0.4MB/s；在正式训练前改选该服务器CPU，三组统一Torch2.7.1+cpu。没有在本机训练，没有CPU/GPU混合主结果；没有声称执行过GPU计时比较。

三组共同使用修复后的100个nuPlan scenes、5 outer folds×4 inner folds×3 seeds、184D、LayerNorm184→64→SiLU→32→SiLU→1（14321参数）、AdamW lr0.001/WD0.0001/clip5、LayerNorm-only、SF K18/WF K19和各自native candidate pool/独立exact gains。复用已审计的motion donor隔离缓存，保持native ordering；不需要原始nuPlan数据库或重新运行backbone。6个pool成员差异scene始终保留。

每个scene的合法list为no-op和全部same-K swaps。no-op utility=0、logit=0，无新增feature或网络参数。部署使用硬argmax；0分并列时no-op优先，与旧maxscore>0规则一致。

- A：原2BCE+RankNet，512 pairs/scene/update，沿用原随机序列。共享ranker与原scene_loss源码直接复用；共享批处理仅合并无跨行交互的MLP运算，需通过原loss/梯度对照。
- B：CE(q,p)，q=softmax([0,D]/T)，p=softmax([0,score])，T=0.05m。
- C：B+λ Σp(a)φ(max(−D(a),0))，λ=20/m，φ(x)=x²/(c+x)，c=0.1m。φ(0)=0，负尾惩罚连续且导数≤1，降低无界二次权重让单scene支配梯度的风险。C相对B只增加这一项，不同时换成另一种expected-utility loss。

每scene等权，整scene loss再平均；不按该scene的gain范围缩放，也不按action数加权。padding不属于合法action，概率恒为0。A保留pair sampling，B/C使用全部action list。

每objective×backbone×outer fold独立训练4×3条60-scene inner trajectories到1000，保存50/100/250/500/1000。唯一选步准则是先平均3seeds再平均80个inner-val scenes的raw mean U，同分取较早步数。温度、λ、c固定，无超参搜索；trimmed/worst-tail仅报告。共360 inner trajectories及30独立选步。锁定后按3seeds从头训练全部80scenes到选定步数，共90 refits，之后才读取outer-test labels统一报告。A/B/C全部使用同一服务器环境重跑，旧CPU数值仅存档。

主指标为硬选择U、scene bootstrap95% CI、fold/seed稳定性、Top1 regret=G1−U、oracle percentile、capture、worst5/10% U、catastrophic selection、no-op frequency及两个条件错误率；AUC/pairwise只诊断。Oracle percentile沿用旧的beneficial-headroom scene内最佳swap百分位；no-op纳入regret而非混进旧oracle-rank定义。

预定判定：SF相对本轮A的paired CI下界>−2mm；WF mean-U CI下界>0、3/3seeds和至少4/5folds正、其余99scene meanΔU相对A>0、oracle-percentile CI上界<50%、D<−0.5m选择率及worst5%不差于A。逐项报告通过情况，不能以“不显著下降”代替非劣检验。

WF固定极端scene `aefc75dc572356d4__0` 的敏感性在执行前指定，全100仍是主结果，禁止利用其余99数据重新调参。CI先平均seeds再对100独立scene抽样5000次；配对比较使用同scene差。CI条件于已拟合模型，不涵盖所有nested重新拟合不确定性。Val100已经反复用于开发，属于探索性结果；risk是软惩罚，不保证未见场景安全，也不证明universal relevance。

传输采用shared120与per-agent future16去重表示；本地及服务器逐份验证4200个X的float32矩阵字节与原缓存一致。重新压缩NPZ的容器哈希可以变化，原NPZ SHA与X字节SHA保留；数据数值与ordering不能变化。
