# 复核与复现

计算环境：48329服务器已存在的confirmation Python，CPU，CUDA_VISIBLE_DEVICES为空，Torch2.7.1，2线程；未执行训练和backbone forward。

需要旧目录data_size_learning_curve_v1中的冻结features/gains、已选ranker checkpoints、outer split与原evaluation记录。主交付ZIP不包含原始DB或backbone权重；服务器保留完整旧目录。

`run.py`先核验REGISTRATION与旧缓存/权重，再对90个checkpoint执行CPU只读score重建和原决策核验。全局REPLAY_GATE通过后才进入全部1/5/10%分解。原score未保存，no-op未执行a1身份缺失的限定必须保留。

`postprocess_delivery.py`是计算完成后的独立复算与交付工具，不参与模型决策或阈值选择：核验53,676条分解、t区间、m=1层内计数，附加step描述、图与交付包。其绝对路径默认/root/autodl-tmp。补充源文件在ZIP之外同步交付，不修改原REGISTRATION。

入口：在服务器目录运行 `python run.py`；之后运行 `python postprocess_delivery.py`。重放会覆盖本诊断输出，不应覆盖旧学习曲线目录。图与敏感性分析均仅作描述。独立复算结果见DELIVERY_AUDIT.json；本地archive SHA/CRC见LOCAL_DELIVERY_VERIFICATION.json。
