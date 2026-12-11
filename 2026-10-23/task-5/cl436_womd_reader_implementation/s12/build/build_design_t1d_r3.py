"""CL436: driver design r3 from r2 (CL536 point 2, CL538 section 4). Creates a new file and its diff; r2 is only read.

Changed: the standing line, 2.4 (full command lines, two stages), 2.5 (where it runs), 4 (one more directory), 5 (the
driver's own guards), 7 (what is still to be approved). Everything else is copied.
"""
import difflib
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]
SRC = S / 'src/DESIGN_T1D_REAL_PROVIDER_DRIVER_r2.md'
OUT = S / 'src/DESIGN_T1D_REAL_PROVIDER_DRIVER_r3.md'
DIFF = S / 'records/D08_design_t1d_r2_vs_r3.diff'
H = '/home/thsxw/cl436_womd_reader'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
TS, T, D = H + '/tests_t1d', H + '/t1d', H + '/dev_33'
LOW = 'nice -n 19 ionice -c2 -n7 '
TRAIN = '/mnt/evo/thsxw/womd_train/converted_v2'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def between(text, first, following, new):
    need(text.count(first) == 1 and text.count(following) == 1, 'anchor ' + first)
    a, b = text.index(first), text.index(following)
    need(a < b, 'anchor order ' + first)
    return text[:a] + new + text[b:]


def swap(text, old, new):
    need(text.count(old) == 1, 'anchor ' + old[:50])
    return text.replace(old, new)


def seed(s):
    return (LOW + PY + ' -B ' + TS + '/t1d_seed.py --population ' + T + '/inputs/population.json --population-sha <POP_SHA> -- '
            '--config ' + T + '/inputs/config.json --mode real --root ' + T + '/run --release ' + T + '/release/RELEASE.json '
            '--release-sha <RELEASE_SHA> seed %d < /dev/null' % s)


env = ['cd ' + D,
       'export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1',
       'export TMPDIR=' + H + '/tmp PYTHONDONTWRITEBYTECODE=1',
       'export PYTHONPATH=' + D + ':' + D + '/cl298:' + D + '/frozen:/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code']
stage_a = [
    LOW + PY + ' -B ' + TS + '/t1d_prepare.py --package ' + D + ' --out ' + T + ' --shard ' + TRAIN + '/00008 --shard '
    + TRAIN + '/00020 --per-shard 100 < /dev/null',
    LOW + PY + ' -I -B ' + TS + '/t1d_check.py before --package ' + D + ' --out ' + T + ' < /dev/null']
stage_b = [seed(20261006), seed(20261007), seed(20261008),
           LOW + PY + ' -B -m womdr.entry --config ' + T + '/inputs/config.json --mode real --root ' + T + '/run joint < /dev/null',
           LOW + PY + ' -B -m womdr.entry --config ' + T + '/inputs/config.json --mode real --root ' + T + '/negative/run '
           '--release ' + T + '/negative/release/RELEASE.json --release-sha <NEGATIVE_RELEASE_SHA> seed 20261006 < /dev/null',
           LOW + PY + ' -I -B ' + TS + '/t1d_check.py after --package ' + D + ' --out ' + T + ' < /dev/null']
fence = '```'

text = SRC.read_text(encoding='utf-8')
first = text.split('\n', 1)[0]
text = swap(text, first, '# CL436 设计第 3 版（只提案，未实现、未运行）：真实提供者走完四个阶段、三个种子进程与 joint')
text = swap(text, '依据 CL525 第 3 节 4.4、CL530 第 3 节。',
            '取代第 2 版（`%s`）。依据 CL525 第 3 节 4.4、CL530 第 3 节、CL536 第 2 点、CL538 第 4 节。'
            % hashlib.sha256(SRC.read_bytes()).hexdigest())

text = between(text, '### 2.4 进程与顺序', '## 3 读哪些文件', '\n'.join([
    '### 2.4 进程、顺序与完整命令行',
    '',
    '分两次启动，各是一个 bash 主脚本。每个 python 进程都是主脚本的直接子进程，依次运行，任何一个返回码不是预期就停。',
    '',
    '三个摘要 `<POP_SHA>`、`<RELEASE_SHA>`、`<NEGATIVE_RELEASE_SHA>` 只有 A 段生成文件以后才有。B 段主脚本写入这三个值的原文，再按整份脚本的 SHA 送审。',
    '',
    '两个主脚本共同的环境：',
    '',
    fence,
] + env + [
    fence,
    '',
    'A 段，准备与运行前核对（不启动读取器）：',
    '',
    fence,
] + stage_a + [
    fence,
    '',
    'B 段，读取器。预期返回码依次是 0、0、0、0、4、0：',
    '',
    fence,
] + stage_b + [
    fence,
    '',
    '两段在 241 上各自的启动行（首条命令 `nvidia-smi`）：',
    '',
    fence,
    'setsid nohup bash ' + TS + '/master_t1d_a.sh > ' + H + '/t1d_a.log 2>&1 < /dev/null &',
    'setsid nohup bash ' + TS + '/master_t1d_b.sh > ' + H + '/t1d_b.log 2>&1 < /dev/null &',
    fence,
    '',
    '- `--release` 与 `--release-sha` 必须写在 `seed` 之前：`womdr/entry.py:50-51` 把它们定义在顶层解析器上。`entry.py:3` 的用法说明写在 `seed` 之后，那一行是错的（没有改代码）。',
    '- 负对照用未替换常量的原样入口。放行绑定运行根（`release.py:139`），所以它有自己的一份演练放行。',
    '',
    '### 2.5 在哪里跑',
    '',
    '241。CPU、`nice 19`、`ionice -c2 -n7`。CL536 第 2 点与说明 02 补充 01 第 2 点：上面各进程的命令行只含本任务自己的路径与模块名，不需要点名的例外。命令行里出现的任务外路径只有 Python 解释器、`PYTHONPATH` 中冻结的策略代码目录与两个训练侧分片目录。',
    '',
    '启动前按说明 02 A1 读一次空间与进程表并保存：`/home`、`/mnt/evo`、MemAvailable 用 T2 的三个阈值。',
    '', '',
]))

text = swap(text, '全部写在 241 `/home/thsxw/cl436_womd_reader/t1d/`（新目录，独占创建）：',
            '脚本放在 241 `%s/`（新目录），日志是 `%s/t1d_a.log` 与 `t1d_b.log`。产物全部写在 `%s/`（新目录，独占创建）：'
            % (TS, H, T))
text = swap(text, '**内存替换不会被代码清单发现**（`match_manifest` 只核磁盘文件）。所以驱动与演练放行不得进入正式放行，正式只能用 `-m womdr.entry`。', '\n'.join([
    '**内存替换不会被代码清单发现**（`match_manifest` 只核磁盘文件）。所以驱动与演练放行不得进入正式放行，正式只能用 `-m womdr.entry`。',
    '',
    '驱动关掉的是 real 模式的一道闸，所以它自己在替换之前用代码强制下面各条，任何一条不成立即退出，不进入 `entry.main`：',
    '',
    '- `--root` 的 realpath 在 `%s/` 之内，`--mode` 是 real；' % T,
    '- 配置与放行全文不含 `womd_eval`；放行 `locators` 的每个路径都在两个训练侧分片目录之内；',
    '- 人群文件的摘要等于 `--population-sha`，并且与登记人群不相等。',
]))
text = text[:text.index('## 7 需要批准的')] + '\n'.join([
    '## 7 需要批准的',
    '',
    '在哪里跑已由 CL536 第 2 点定了。其余按顺序：',
    '',
    '1. 本设计，以及第 3 节各路径的点名（含读 200 个训练侧文件，其中有训练标签）。',
    '2. 脚本写好、在合成数据上跑通并报 SHA 之后：批准 A 段一次。',
    '3. A 段通过、B 段主脚本填入三个摘要并报 SHA 之后：批准 B 段一次。',
    '',
    '任何一步都还没有实现或运行。任一项不符即停，不重跑。我估计总共 30 分钟以内（未实测）。',
    '',
])
need(not OUT.exists() and not DIFF.exists(), 'output exists')
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
with open(str(DIFF), 'x', encoding='utf-8', newline='\n') as f:
    f.writelines(difflib.unified_diff(SRC.read_text(encoding='utf-8').splitlines(True), text.splitlines(True),
                                      SRC.name, OUT.name))
for p in (OUT, DIFF):
    print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
