import hashlib, json, os, re
H = os.path.dirname(os.path.abspath(__file__))
T = open(os.path.join(H, 'results/real/TABLES_CL247.md'), encoding='utf-8').read()
parts = re.split(r'(?m)^(?=### )', T)
by = {}
for p in parts:
    m = re.match(r'### 表 (A\d+[-\d]*)', p)
    if m: by[m.group(1)] = p
a7 = by['A7']; i = a7.index('#### 三系统平均'); j = a7.index('#### 系统 20261006')
a7avg = a7[:i] + a7[i:j]
sha = lambda p: hashlib.sha256(open(os.path.join(H, p), 'rb').read()).hexdigest()
meta = json.load(open(os.path.join(H, 'results/real/out/SUMMARY.json'), encoding='utf-8'))['meta']
head = f"""# REPORT CL247：偏差来源、中位数先验与原生模态重排序（dev，嵌套；只读已存输出）

执行方 Claude Code，2026-11-17。派发 `PROMPT_CL247_bias_audit_native_rerank.md` `681aec7922720a4117a05deb63155172fa981ae4b2cbe1bb5a92663a836784d2`；规格 `SPEC_CL247_v1_0.md` `310613e7ee6d242c0d3a6453de226054516701334a449333036132beb38d4d8f`（开工前与 `SHA256SUMS_SPEC.txt` 核对一致）。本报告只给定义、数字与核对，不解读。

- 真实运行：241 `/home/thsxw/cl131/cl247_bias/real/`，{meta['started']} – {meta['finished']}（241 时钟），rc = 0；每颗种子读一次 dev 真值（访问日志第 35 条）。
- 冻结代码：`cl247_run.py` `{meta['script_sha256']['cl247_run.py']}`、`cl247_core.py` `{meta['script_sha256']['cl247_core.py']}`，部署 tar `2a0031d5f15626156c43850a8364848f75c9b473c65904550ca6ff67a4878516`（`CODE_FREEZE_CL247.md`）。numpy {meta['numpy']}；Δ = {meta['delta_mm']} mm。
- 输出（本机 `results/real/out/`，取回后 SHA 与 241 逐个一致）：`SUMMARY.json` `{sha('results/real/out/SUMMARY.json')}`、`PROFILES.json` `{sha('results/real/out/PROFILES.json')}`、`RUN_CHECKS.json` `{sha('results/real/out/RUN_CHECKS.json')}`、三个 `PER_WINDOW_s*.csv`（逐窗标量，不含 e、真值或 CV 预测）。
- 记号：U 为总收益（mm，三级聚合，全部 2,915 窗零扩展），带为名义 98.75% 日级学生化重抽带；配对差为"逐窗差 → 三级聚合 → 带"，三系统平均用逐日三系统平均序列（均照 CL243 / CL244）。版本名中 "R-native(·)" 为只在可替换窗口出手的主版本，"-all" 为全部窗口可出手的补充版本（实现细节第 10 条）。e = Top-1 − 真值，x 沿 t0 车头方向（第 3.1 节）。

## 1. 摘要表

"""
s1 = ''.join(by[k] for k in ('A1', 'A2', 'A4', 'A5', 'A6')) + a7avg
s2 = '\n## 2. 完整表\n\n' + T
s3 = '\n' + open(os.path.join(H, 'report_static_cl247.md'), encoding='utf-8').read() + open(os.path.join(H, 'report_static_cl247_b.md'), encoding='utf-8').read()
s4 = '\n## 4. 文件与 SHA-256\n\n见同目录 `SHA256SUMS_CL247.txt`（本报告自身的 SHA 不在其中，另见回复）。\n'
open(os.path.join(H, 'REPORT_CL247.md'), 'w', encoding='utf-8', newline='\n').write(head + s1 + s2 + s3 + s4)
files = ['PROMPT_CL247_bias_audit_native_rerank.md', 'SPEC_CL247_v1_0.md', 'SHA256SUMS_SPEC.txt', 'CODE_FREEZE_CL247.md',
         'code/cl240_core.py', 'code/cl243_core.py', 'code/cl244_core.py', 'code/cl247_core.py', 'code/cl247_run.py',
         'code/config_real.json', 'code/config_dry.json', 'code/tests/test_cl247.py', 'build_deploy.py', 'deploy_cl247_v1.tar',
         'deploy_cl247_v2.tar', 'deploy_cl247_v3.tar', 'make_report_cl247.py', 'build_report_cl247.py', 'report_static_cl247.md',
         'report_static_cl247_b.md', 'ref/core_v12.py', 'results/real/out/SUMMARY.json', 'results/real/out/PROFILES.json',
         'results/real/out/RUN_CHECKS.json', 'results/real/out/PER_WINDOW_s20261006.csv', 'results/real/out/PER_WINDOW_s20261007.csv',
         'results/real/out/PER_WINDOW_s20261008.csv', 'results/real/run.stderr', 'results/real/run.time', 'results/real/run2.sh',
         'results/real/TABLES_CL247.md', 'results/stage1/dry_out/SUMMARY.json', 'results/stage1/dry_out/RUN_CHECKS.json',
         'results/stage1/replay_out/REPLAY.json', 'results/stage1/tests.log', 'remote/s_139_query.sh', 'remote/s_139_query2.sh',
         'remote/ssh139/stdout.txt', 'remote/ssh139b/stdout.txt', 'remote/s_stage2.sh', 'remote/s_probe1.sh']
with open(os.path.join(H, 'SHA256SUMS_CL247.txt'), 'w', encoding='utf-8', newline='\n') as f:
    for p in files:
        f.write('%s  %s\n' % (sha(p), p))
print('ok')
