# 已完成单seed的提前提取

用途：在另两个seed继续运行时，只读提取seed20261003的完整r1/r2结果。无需GPU，不重训、不新增推理、不更改原始代码或结果。原有三个seed的计划继续执行。

将ZIP下载到Windows Downloads，在本地WSL/PyCharm终端上传：

```bash
scp -P 52950 /mnt/c/Users/12254/Downloads/val_r2_single_seed_extract_v1.zip \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/
```

在服务器另开一个终端执行。文件解压到原实验包的外面，不能放进 `val_r2_three_seed_v1` 包内：

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -m zipfile -e \
  /root/autodl-tmp/val_r2_single_seed_extract_v1.zip /root/autodl-tmp

nice -n 10 /root/autodl-tmp/envs/confirmation/bin/python -u \
  /root/autodl-tmp/val_r2_single_seed_extract_v1.py
```

默认读取原workspace及seed20261003，写入独立新目录：

`/root/autodl-tmp/val_r2_seed20261003_early_v1`

脚本先校验原合同、资产、面板、原r1参考、所选seed的100条完成记录及96份r2矩阵，再生成逐场景表、汇总、简短报告与原始矩阵备份。不会读取另两个seed的进行中r2行，也不要求整个三seed任务的最终exitcode已存在。原r1参考和不可变资产仍按原协议完整校验。

最终显示 `Archive` 与 `SHA256`。在本地WSL/PyCharm终端下载、校验：

```bash
scp -P 52950 \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/val_r2_seed20261003_early_v1.tar.gz \
  /home/thsxw/val_r2_seed20261003_early_v1.tar.gz
sha256sum /home/thsxw/val_r2_seed20261003_early_v1.tar.gz
cp /home/thsxw/val_r2_seed20261003_early_v1.tar.gz /mnt/c/Users/12254/Downloads/
```

## 输出口径

- 主分析：同一96个r2合法场景，逐场景等权，复用原100父日志的2000次bootstrap，并按有效场景掩码统计；另列全部100场景的累计指标。
- `G_le1_m` 与 `G_le2_m`：包含原输入的累计oracle改善空间；`additional_r2_m`：第二次替换增加的累计改善空间。这一增量非负是构造结果。
- `exact_r2_shell_max_gain_m`：必须做两次替换的最大收益，可为负。
- r2全动作均匀平均收益、有益/有害动作比例、同模型oracle Top-5%均值及其相对均匀随机的差值。
- r1与r2自身Top-5%均值差仅是不同动作域的描述比较；动作数量不同，不能据此排除搜索极值效应。
- 所有自身oracle选择都使用真实未来，不代表部署时可选，不说明跨seed稳定性或因果交互。
- 提前读数属于已观察Val100上的补充描述，不能根据结果筛掉seed、更改原三seed协议或重新称为独立确认。

打包包含选定seed的原r1/r2矩阵、100个候选池、输入哈希、原bootstrap计划及原程序，供进一步核对；不包含模型权重和整个三seedworkspace。保留的原合同/参考清单涉及未打包的其他模型，不能把该备份当完整实验部署包。

本地7项统计测试通过；未在本地执行服务器资产校验或GPU推理。服务器首次执行会检查实际文件；校验失败不会改动原结果。若输出目录已存在，使用新的 `--output` 名称，不覆盖旧目录。
