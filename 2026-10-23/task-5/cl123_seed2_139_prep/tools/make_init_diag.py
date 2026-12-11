"""CL123 W5: INIT_DIAG_CROSSHOST.md from the logged facts only.  python -B tools/make_init_diag.py  (writes INIT_DIAG_CROSSHOST.md, exclusively)"""
import hashlib
import itertools
import json
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T5 = os.path.dirname(HERE)
EV = os.path.join(HERE, 'evidence')


def diag_lines(path, prefix):
    out = {}
    for line in open(path, encoding='utf-8', errors='replace'):
        if line.startswith(prefix + ' {'):
            try:
                row = json.loads(line[len(prefix) + 1:])
            except ValueError:  # the diag script also printed each line cut at 300 characters; the full line follows it
                continue
            out[row.get('variant') or row.get('label')] = row
    return out


def sha_file(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


d139 = diag_lines(os.path.join(EV, '139_diag', 'diag_stdout.txt'), 'DIAG')
p243 = diag_lines(os.path.join(EV, '139_diag', 'diag_stdout.txt'), 'PARAMSHA')['file_243']
d241 = diag_lines(os.path.join(T5, 'cl117_port_entry', 'sandbox_log', '0021_10.4.42.241', 'stdout.txt'), 'DIAG')
sums241 = {l.split()[1].split('/')[-2]: l.split()[0] for l in open(os.path.join(EV, '241_diag', 'sha256sum_241.txt'), encoding='utf-8') if 'init_01' in l and l.strip().endswith('.pt')}
params = {'243 file (T8)': os.path.join(EV, '139_diag', 'init_01', 'file_243', 'param_sha.json')}
for v in ('entry', 'nocuda', 'nocuda_avx2', 'nocuda_default'):
    params['241 ' + v] = os.path.join(EV, '241_diag', v, 'param_sha.json')
for v in ('entry', 'nocuda', 'nocuda_avx512', 'nocuda_avx2', 'nocuda_default', 'nocuda_mklcompat', 'nocuda_avx2_mklcompat'):
    params['139 ' + v] = os.path.join(EV, '139_diag', 'init_01', v, 'param_sha.json')
maps = {k: json.load(open(v, encoding='utf-8')) for k, v in params.items()}
tdiff = json.load(open(os.path.join(EV, 'tensor_diff.json'), encoding='utf-8-sig'))

rows = [('243', 'T8 运行保存的文件（D03）', '85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd', p243['param_bytes_sha256'], '未测（243 只读；lscpu：AMD Ryzen 9 9950X，有 avx512f）', '—', '—')]
for v in ('entry', 'nocuda', 'nocuda_avx2', 'nocuda_default'):
    r = d241[v]
    assert sums241[v] == r['initial_model_state_sha256']
    rows.append(('241', v, r['initial_model_state_sha256'], r['param_bytes_sha256'], r['cpu_capability'], r.get('ATEN_CPU_CAPABILITY') or '（未设）', '（CL117 未记录）'))
for v in ('entry', 'nocuda', 'nocuda_avx512', 'nocuda_avx2', 'nocuda_default', 'nocuda_mklcompat', 'nocuda_avx2_mklcompat'):
    r = d139[v]
    rows.append(('139', v, r['initial_model_state_sha256'], r['param_bytes_sha256'], r['cpu_capability'], r.get('ATEN_CPU_CAPABILITY') or '（未设）', r.get('MKL_CBWR') or '（未设）'))

groups = {}
for k, m in maps.items():
    groups.setdefault(json.dumps(m, sort_keys=True), []).append(k)
glist = sorted(groups.values(), key=lambda g: (-len(g), g[0]))
names = {}
for i, g in enumerate(glist):
    for k in g:
        names[k] = 'G%d' % (i + 1)

out = ['# INIT_DIAG_CROSSHOST：初始权重跨机诊断（CL123 W5）', '',
       '只写事实；推断标【推断】。种子 20261006，rev11 入口的建模顺序（`diag_init.py` / `diag_init_v2.py`，见 CL117 D06 与本任务 D05）。',
       '来源：139 sandbox_log #20（`evidence\\139_diag\\diag_stdout.txt`）；241 CL117 sandbox_log #21（只读引用）与本任务 #8–#13；243 本任务 #4–#7 与 #20 中 `param_sha_of_file.py` 的输出。', '',
       '## 1. 整文件 SHA、参数字节 SHA、实际 cpu_capability', '',
       '| 主机 | 变体 | initial_model_state.pt SHA256 | 参数字节 SHA256 | cpu_capability | ATEN_CPU_CAPABILITY | MKL_CBWR | 参数组 |', '|---|---|---|---|---|---|---|---|']
for host, v, f, p, cap, aten, mkl in rows:
    key = '243 file (T8)' if host == '243' else '%s %s' % (host, v)
    out.append('| %s | %s | `%s` | `%s` | %s | %s | %s | %s |' % (host, v, f, p, cap, aten, mkl, names[key]))
out += ['', '"参数组"：每个参数逐一 SHA256 完全相同的为同一组。139 上 `num_threads` = 16，241 上 = 24（DIAG 行）。torch 版本：两机均为 2.11.0+cu128。', '',
        '另：139 上种子 20261007（S4/S5 用的 payload，rev11 建模顺序，不设 CPU 变量）`entry` 与 `nocuda` 均得 `af7e8bbc939845a55617b827c78aac32679c3fd43fdcff909f12940ae0010e28`（参数字节 `823994f54e5236f82577b0099796894713b3a99bb12dd23986fe063666a2129a`），与种子 20261006 的 `85e6b420…` 不同。', '',
        '## 2. 参数组两两比较（按参数名列出不同的参数）', '']
for i, g in enumerate(glist):
    out.append('- G%d：%s' % (i + 1, '、'.join(g)))
out.append('')
reps = [g[0] for g in glist]
for a, b in itertools.combinations(range(len(reps)), 2):
    ma, mb = maps[reps[a]], maps[reps[b]]
    diff = sorted(k for k in ma if ma[k] != mb.get(k))
    out.append('### G%d 对 G%d：%d / %d 个参数不同' % (a + 1, b + 1, len(diff), len(ma)))
    out.append('')
    out.append(', '.join('`%s`' % k for k in diff) if diff else '（无）')
    out.append('')
out += ['## 3. 元素级差异（本地 torch 2.8.0+cpu 只读加载三个文件：243 `85e6b420…`、241 `d19ee90c…`、139 default `a0752038…`；`evidence\\tensor_diff.json`）', '',
        '| 比较 | 不同的张量数 | 说明 |', '|---|---|---|']
for pair, rows_ in tdiff['pairs'].items():
    pe = rows_.get('pos_encoder.pe')
    mx = max((r.get('max_abs', 0) for r in rows_.values()), default=0)
    note = 'pos_encoder.pe：%d/%d 个元素不同，最大绝对差 %.3g，最多 %d ULP' % (pe['differing'], pe['elements'], pe['max_abs'], pe['max_ulp']) if pe else ''
    out.append('| %s | %d | 全部张量中最大绝对差 %.3g；%s |' % (pair, len(rows_), mx, note))
out += ['', '## 4. 139 上哪种设置得到 243 的 85e6b420…、哪种得到 241 的 d19ee90c…', '',
        '- 得到 243 的 `85e6b420…`：139 的 `entry`、`nocuda`、`nocuda_avx512`、`nocuda_avx2`、`nocuda_mklcompat`、`nocuda_avx2_mklcompat` 六种（参数字节均为 `0358c2e7…`，与 243 文件在 139 上 `torch.load` 后算出的相同）。',
        '- 得到 241 的 `d19ee90c…`：**没有**。139 的 `nocuda_default` 得 `a0752038…`，也不等于 241 的 `nocuda_default`（`8ee995c7…`）。', '',
        '## 5. 只写事实的归纳与【推断】', '',
        '- 事实：243/139 与 241 在 `ATEN_CPU_CAPABILITY` 相同（都为 avx2）时初始权重仍不同，且只差 `pos_encoder.pe` 一个张量；`default` 分派在两台机器上都改变同一组 58 个张量，两台的 default 结果之间也只差 `pos_encoder.pe`。',
        '- 事实：`MKL_CBWR=COMPATIBLE` 在 139 上不改变任何参数。',
        '- 【推断】58 个随 `default` 改变的张量是随机初始化的权重（Linear/attention 的 weight、部分 bias、P、Q），差异来自 ATen 向量化随机数/初始化内核在 DEFAULT 与 AVX2/AVX512 路径上的不同实现；AVX2 与 AVX512 在这些内核上结果相同。',
        '- 【推断】`pos_encoder.pe` 是由 sin/cos/exp 计算出的固定位置编码缓冲区（不是随机数），241 与 243/139 的差异不随 ATen 分派变化，可能来自主机相关的数学库路径（例如 Intel 与 AMD CPU 上不同的 MKL/VML 或 libm 实现、或线程数 24 对 16）；本任务未做进一步区分。',
        '- 【推断】由此，"在 241 上复现 243 的初始权重"不能靠 `ATEN_CPU_CAPABILITY`/`MKL_CBWR` 达到；而 139 与 243（同型号 CPU、同环境拷贝）不设任何变量即得到相同的初始权重。', '']
path = os.path.join(HERE, 'INIT_DIAG_CROSSHOST.md')
with open(path, 'x', encoding='utf-8', newline='\n') as handle:
    handle.write('\n'.join(out))
print(sha_file(path), 'INIT_DIAG_CROSSHOST.md', [(i + 1, g) for i, g in enumerate(glist)])
