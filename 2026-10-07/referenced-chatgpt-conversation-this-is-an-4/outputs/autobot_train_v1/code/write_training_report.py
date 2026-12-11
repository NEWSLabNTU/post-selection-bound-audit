# -*- coding: utf-8 -*-
import json,pathlib,datetime,hashlib
L=pathlib.Path(__file__).absolute().parents[1];D=L/'completed_BC';E=D/'evidence'
r=json.loads((D/'COMPLETION_READBACK.json').read_text(encoding='utf-8'))
v=json.loads((D/'LOCAL_VERIFICATION.json').read_text(encoding='utf-8'))
receipt=json.loads((D/'FINAL_RECEIPT_B_C.json').read_text(encoding='utf-8'))
assert v['source_report_matches'] and v['source_archive_matches'] and v['files_checked']==688
assert r['frozen_executor_sha256_verified'] and r['final_weights_hash_verified']
assert not r['post_BC_snapshot']['changes']
names={'autobot':'AutoBot','gate_lr1e-3':'门槛简单模型（1e-3）','gate_lr3e-4':'门槛简单模型（3e-4）','noagent_lr1e-3':'无 agent 参照（1e-3）','noagent_lr3e-4':'无 agent 参照（3e-4）'}
lines=['# AutoBot 正式训练与训练后核验报告','',
'**结论：阶段 B 的五次正式训练全部成功，每次完成100个 epoch、6,900次有效更新；阶段 C 的重复前向、评估逐位重放和五次恢复重放均通过。三个最终权重及日志已经取回本机并核对哈希。**','',
'独立质量集检查尚未进行，因此本报告尚不判定 AutoBot 的质量准入状态；本轮没有访问质量集或封存集，没有启动 H 或 selector 实验。','',
'本报告依据服务器完成后的只读复核整理。原始服务器 report.md 保持原样，其中阶段 A 的“尚未授权”属于历史记录；当前状态以本报告及 B/C 完成回执为准。时间均为 UTC。','',
'## 一、训练规格与完成情况','',
'冻结规格：mini 的27个训练 vehicle-day 单元、8个验证单元；8,819个训练样本、218个验证窗口。训练 batch=128，每轮69步；每5轮评估一次，评估 batch=1。训练种子和 PYTHONHASHSEED 均为20261013。AutoBot 学习率使用原配置0.00075；两个简单模型各比较0.001、0.0003。','',
'原始 impl_v2、注册和正式数据规格未修改；辅助执行器采用通过全部恢复/监控分支核验的 code_r3 版本。训练全程由服务器串行驱动运行，读取次序与五份预先生成的清单核对。','',
'| 运行 | 完成轮数 | 有效更新 | 运行耗时（分钟） | 显存峰值（GiB） | 选中 checkpoint |',
'|---|---:|---:|---:|---:|---:|']
for x in r['runs']:
 lines.append(f"| {names[x['name']]} | {x['epochs']} | {x['steps']:,} | {x['seconds']/60:.2f} | {x['peak_gpu_MiB']/1024:.2f} | epoch {x['selected_epoch']} |")
total=sum(x['seconds'] for x in r['runs'])
lines+=['',f'五次进程记录的运行耗时合计 {total/3600:.2f} 小时，均为返回码0；正式训练没有中断、恢复或重跑。每次有效步骤序号1–6900、epoch序号1–100连续，20次评估齐全。冻结封装执行损失、梯度、参数与优化器状态的有限性检查；自动次序监控及结束检查均通过。','',
'B1通过：2026-10-13T12:51:31Z；五次训练完成：2026-10-13T19:23:03Z；C完成：2026-10-13T19:48:59Z；服务器主归档完成：2026-10-13T19:49:55Z。C耗时约25分56秒，主归档约56秒。','',
'## 二、权重选择','',
'按登记的三次验证滑动平均选择 checkpoint，指标并列取较早者。两个简单模型的学习率均选择1e-3；三个最终权重均选择 epoch 100。选择末轮不构成修改 epoch 预算或追加训练的理由。','',
'| 模型 | 本机权重 | SHA256 |','|---|---|---|']
for w in r['final_weights']:
 relative=w['path'].split('/autobot_train_v1/')[1]
 p=E/pathlib.PurePosixPath(relative)
 lines.append(f"| {w['model']} | [{p.name}](<{p.as_posix()}>) | `{w['sha256']}` |")
lines+=['',
'## 三、阶段 C 核验','',
'- **C1 重复前向：** 三个最终权重在全部218个验证窗口上，重复前向轨迹差与概率差均为0，Top-1模态编号完全相同。','- **C2 槽位排列（描述）：** 使用固定盐 autobot-slot-v1，每窗口3个排列。AutoBot 最大轨迹差7.6293945e-6 m、最大概率差1.7881393e-7；两个简单模型的差均为0。三者均无Top-1翻转。记录的是654次排列中的翻转次数0，因此改变窗口数也为0；结论限于所测输入和权重。采用提示词允许的固定排列备选方法，排列与样本绑定规则保存在冻结 phase_c.py。','- **C3 新进程评估重放：** 三个最终权重与训练期间对应 epoch 保存的逐窗口轨迹、模态概率和窗口指标全部逐位相同。','- **C4 恢复重放：** 五次运行分别从epoch45恢复到50；完整checkpoint、每步损失、读取次序、epoch记录、调度器、四类随机状态与评估输出均逐位相同。重放使用新目录及原冻结入口，未写原训练目录。','- **C5 随机状态：** 对epoch45–50逐轮核对，Python与NumPy状态不变；torch CPU状态的变化恰好对应每轮一次 DataLoader 基础种子抽取。CUDA保存与恢复由C4完整重放支持。这不是对全部100轮所有代码分支的逐轮随机路径证明。','',
'代码路径依据：冻结 train_wrapper.py 的 make_loader、epoch_order、evaluate、main；UniTraj BaseDataset 的缓存读取和 collate_fn；已安装 PyTorch DataLoader 和 DistributedSampler。缓存清单构造阶段的NumPy shuffle发生在训练循环之前；DistributedSampler使用自己的生成器，wrapper检查和实际读取各生成一次本轮索引，但不消耗CPU全局生成器。num_workers=0且loader.generator=None时，迭代器仍抽取一次CPU基础种子，单进程读取不使用该种子做随机增强。验证是逐窗口直接读取，没有新增 DataLoader 迭代器。AutoBot的训练dropout作用在CUDA张量，eval时关闭；代码未在本轮训练/验证调用概率分布采样。','',
'因此，已核对的冻结循环中，torch CPU重新播种的差异未被识别为改变实际样本次序或前向随机性的来源；这不扩展为显式循环与原生 Lightning Trainer 全流程逐位等价的结论。源码出处与哈希见 COMPLETION_READBACK.json，逐轮状态比较见各 replay 目录的 C4_C5.json。','',
'## 四、执行记录、局限与补充核对','',
'1. 恢复/监控测试11个分支通过；7次GPU启动累计114.684秒，未超8次/900秒。ALL_PASS形成于2026-10-13T12:51:23Z。正式执行器SHA256再次核对一致。',
'2. 主报告的测试交接正文于2026-10-13T12:58:03Z补记，晚于开训；没有倒填时间。e分支的干运行启动命令证据也在该时点补存，原ALL_PASS的e判定/文件处理证据不能冒称包含早于开训的该命令回执。',
'3. 原始记录披露部分阶段A短命只读命令、B初始化探针未留存子PID。正式串行驱动的直接CPU/GPU子进程有PID记录。未补造遗漏PID。',
f"4. 训练后只读复核：既有目录 {r['post_BC_snapshot']['before']:,} 条与 {r['post_BC_snapshot']['after']:,} 条文件记录一致，大小/mtime变化0条。该比较不等于对全部既有文件重新做内容哈希；三个最终权重和冻结执行器另做SHA256复核并通过。",
'5. 运行后取回报告时，两次本机归档辅助工具因 Python 版本不支持压缩/解压参数而退出；修正了传输工具，保留日志后完成复制核验。未改服务器文件、实验代码、权重或研究判据，也未新增GPU实验。',
'6. 质量集规模、城市核验与准入比较尚待另行执行；首次质量检查前仍需落实登记修订路径的内存、磁盘与训练机器。','',
'## 五、本机交付与校验','',
f"报告原文SHA256：`{receipt['report_sha256']}`。主归档SHA256：`{receipt['archive_sha256']}`。",
f"主归档与补充测试日志已解压到 evidence/；按服务器清单核验本机 {v['files_checked']} 个已交付文件，全部匹配，三个最终权重单独再次核对。全部checkpoint保留，没有删除。",
'主归档保留正式训练、C核验、日志及冻结执行器；TEST_LOGS_SUPPLEMENT.tgz补齐主归档未打包的恢复分支测试日志。服务器全输出清单保留为B_C_MANIFEST.json，并非其中每个历史辅助文件都已复制到本机。原始报告、最终权重清单、核验JSON与传输回执均保存在同目录。','',
'## 六、最后一节：checkpoint 验证指标','',
'本节仅报告冻结验证集上的选择记录，尚不能代替独立质量集的检查。数值单位为m；汇总按冻结的 recording、vehicle-day、城市层级及四城等权规则。原始 report.md 最后一节保留所有评估epoch的完整数值和滑动平均。','',
'| 运行 | 选中epoch | Top-1 ADE | minADE@6 | 三次平滑minADE@6 |','|---|---:|---:|---:|---:|']
for x in r['runs']:
 m=x['selected_metrics'];lines.append(f"| {names[x['name']]} | {x['selected_epoch']} | {m['top1_ADE']:.6f} | {m['minADE6']:.6f} | {x['smoothed']:.6f} |")
p=D/'训练报告_阶段B与C.md';p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
h=hashlib.sha256(p.read_bytes()).hexdigest()
(D/'训练报告_阶段B与C.sha256').write_text(h+'  '+p.name+'\n',encoding='utf-8')
print('REPORT_WRITTEN',str(p));print('REPORT_SHA256',h)
