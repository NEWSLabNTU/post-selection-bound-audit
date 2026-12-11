"""CL436: gap table r5 and items A to F r3, from r4 and r2 by named replacements. No earlier file is written.

Why, before any check of these drafts ran:
  - one reading of spec line 503 for D and F, made exact: sentence 1 (a pre-read failure blocks the entry) is not
    sentence 2 (failures that end the run; "wrapper" there is the CL168 / CL176 wrapper). Before the first read a refused
    launch does not end the run in my reading; after it, "stop on a failure midway" applies.
  - one citation without its directory (standin/cohort.py:907);
  - R17 now says that the code already allows a rerun in place before the first product.
"""
import difflib
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]
JOBS = {
    ('SECTION_RELEASE_GAPS_r4.md', 'SECTION_RELEASE_GAPS_r5.md'): [
        ('## 冻结之前要你定的缺口（第 3 版，文件修订号 r4；我没有改代码）',
         '## 冻结之前要你定的缺口（第 3 版，文件修订号 r5；我没有改代码）'),
        ('按现文（与 F 同一读法）被拒的种子不许再启动，C 也不续跑。',
         '第 1 颗已读之后，按我对现文的读法（与 F 同一读法：补充说明 04 第 559 行“中途失败即停”、规格第 503 行“No resumed seed”）被拒的种子不许再启动，C 也不续跑。'),
        ('全（就种子而言，须第 503 行裁定）：D(b) 使误启动不留状态。',
         '全（就第一次读取之前种子的误启动而言）：D(b) 使它不留状态。第 1 颗开始读之后发生的误启动代码上也不留状态，但算不算“中途失败”须裁定。'),
        ('| R17 | joint 写出第一个文件之后不能原地重来 |',
         '| R17 | joint 写出第一个文件之后不能原地重来；在那之前失败，代码却允许原地再启动并以返回码 0 完成 |'),
        ('按现行规格不许恢复（F）', '否：按我在 F 的读法不许恢复；C 不重试'),
    ],
    ('SECTION_12_ITEMS_A_TO_F_r2.md', 'SECTION_12_ITEMS_A_TO_F_r3.md'): [
        ('（第 2 版；都只是提议：', '（第 3 版；都只是提议：'),
        ('1. **D 与 F 必须用同一种读法。** 按我在 F 取的读法，D(b) 之后把被拒的种子再启动，同样不合现文。所以 **D(b) 自己关不上你点名的阻断项**：要三件齐全，D(b)、读取之前的规格修订、另一份续跑启动器。',
         '1. **D 与 F 必须用同一种读法，分界是第一次读取。** 第 503 行第 1 句（读取之前的失败只是挡住这一次进入）与第 2 句（哪些失败终止整次运行）是两回事；第 2 句里的 wrapper 指 CL168、CL176（第 61、243 行），不是入口的返回码。所以按我的读法：**第一次读取之前**被拒的启动不终止运行，D(b) 之后可以照常启动；**第 1 颗已读之后**被拒，补充说明 04 第 559 行“中途失败即停”与第 503 行“No resumed seed”不许再启动。所以 **D(b) 自己关不上你点名的阻断项**：要三件齐全，D(b)、读取之前的规格修订、另一份续跑启动器。'),
        ('它还要只有合成队列才有的 `noise._root30`（`cohort.py:907`）',
         '它还要只有合成队列才有的 `noise._root30`（`standin/cohort.py:907`）'),
        ('**按 F 的读法，前三问都答“是”或不许，(b) 只能用于不再启动的情形（误启动）**',
         '**我的读法（与 F 相同）：第一次读取之前不受这些限制；第 1 颗已读之后前三问都读成不许**'),
        ('**关上：** R16（就种子的误启动而言，且须第 503 行的裁定）',
         '**关上：** R16（就第一次读取之前种子的误启动而言；之后发生的须裁定）'),
    ],
}


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


out, diffs = {}, []
for (a, b), pairs in JOBS.items():
    old = new = (S / 'src' / a).read_text(encoding='utf-8')
    for x, y in pairs:
        need(new.count(x) == 1, 'anchor in %s: %s' % (a, x[:40]))
        new = new.replace(x, y)
    out['src/' + b] = new
    diffs += difflib.unified_diff(old.splitlines(True), new.splitlines(True), a, b)
out['records/D16_drafts_r4_to_r5.diff'] = ''.join(diffs)
need(not any((S / k).exists() for k in out), 'output exists')
for k, v in out.items():
    with open(str(S / k), 'x', encoding='utf-8', newline='\n') as f:
        f.write(v)
    print(k, hashlib.sha256((S / k).read_bytes()).hexdigest())
