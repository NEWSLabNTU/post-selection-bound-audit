"""CL436: check the drafts after the review fixes (items r6, gap table r7, process order r4). Static and local. Written
before the run; expected failed 0.

B  every block of src/CL436_REVIEW_FIX_r1.md: its new text is in the output; where the new text does not contain the old
   text, the old text is gone. The named wrong statements of r5 / r6 / r3 are gone.
J  by the syntax tree (CL567 point 4): every import node of joint_main.py is at 9-23 or 218, 236, 274, 285, 289, 308; the
   in-function ones are exactly 218, 236, 274, 285, 289, 308, and the r6 joint walk names exactly these in this order.
A  lines that the new text cites and S47 did not anchor.
X  every file:line citation in the three new drafts names a file that is here and lines inside it (UniTraj files: lines
   in the stored reading r17), as in s41.
Not shown: that the prose is right beyond these items.

usage: s48_review_fix_drafts.py ITEMS GAPS PROCESS        (file names under s12/src)
"""
import ast
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
T5 = R.parent
D = S / 'stage/dev33'
n = failed = 0


def ok(cond, what):
    global n, failed
    n += 1
    failed += not cond
    print(('ok   ' if cond else 'FAIL ') + what)


def lines(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n').split('\n')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


items, gaps, proc = (S / 'src' / a for a in sys.argv[1:4])
OUT = {'ITEMS': items.read_text(encoding='utf-8'), 'GAPS': gaps.read_text(encoding='utf-8'),
       'PROC': proc.read_text(encoding='utf-8')}
BLK = S / 'src/CL436_REVIEW_FIX_r1.md'
ok(sha(BLK) == 'ef5770da5d1e325f0845fcf6130f64f6a030f2efd930de44ef8572dfb85accd2', 'G digest %s' % BLK.name)
spec7 = 'A:553–574 governs the real entry, including its unsuccessful paths.'
blocks, cur, mode = [], None, None
for line in BLK.read_text(encoding='utf-8').split('\n'):
    h = re.match(r'^@@(ITEMS|GAPS|PROC) (\S+)', line)
    if h and mode is None:
        cur = {'t': h.group(1), 'id': h.group(2), 'old': [], 'new': []}
    elif line == '<<<OLD' and mode is None:
        mode = 'old'
    elif line == '===NEW' and mode == 'old':
        mode = 'new'
    elif line == '>>>END':
        blocks.append(cur)
        mode = None
    elif mode:
        cur[mode].append(line)
ok(len(blocks) == 67, 'B blocks parsed %d' % len(blocks))
for b in blocks:
    old, new = '\n'.join(b['old']), '\n'.join(b['new']).replace('@@SPEC7@@', spec7)
    ok(OUT[b['t']].count(new) == 1, 'B %s new text present once' % b['id'])
    if old not in new:
        ok(old not in OUT[b['t']], 'B %s old text gone' % b['id'])
GONE = [('ITEMS', 'joint 进程不经过任何改搜索路径的代码'), ('ITEMS', '其中有三个在访问之前已经导入过'),
        ('ITEMS', '读取之后会因数值停下的有五处'), ('ITEMS', '同在放行一节'), ('ITEMS', '另断言没有 `STATUS.json`'),
        ('ITEMS', '都不可能超过它'), ('ITEMS', '要在读取器里根除'), ('ITEMS', '只核那一刻已载入的包外模块；访问之后才导入的不在其中'),
        ('ITEMS', '访问之前被拒的三个用例'), ('ITEMS', '第 7 项要新加的比较由 N7 落实'), ('ITEMS', '（第 61、243 行），不是入口的返回码'),
        ('ITEMS', '载入哪一份完全由启动时的 `PYTHONPATH` 决定'), ('ITEMS', '它的全部键在 `release.py:250-253`'),
        ('ITEMS', 'A 要先有三件还不存在的脚本'), ('ITEMS', '这一段我核过，没有要反驳的'),
        ('GAPS', '读取之后有五处数值核对会停下'), ('GAPS', '请用户在两条路里定')]
for t, s in GONE:
    ok(s not in OUT[t], 'B gone from %s: %s' % (t, s[:40]))
ok(OUT['PROC'].count('[每个进程之前]') == 3, 'B the process tree has three kinds of pre-launch child')
ok('joint 进程导入的 `womdr` 包内模块（静态闭包 14 个，S41 的 J 项）里没有 `seed_main` 与 `provider`，也没有一处碰 `sys.path`'
   in OUT['ITEMS'], 'B the CL567 sentence is kept, qualified by womdr')
ok('`standin` 里提到 `attempt_consumed` 的只有两处' in OUT['ITEMS'], 'B the CL567 restart sentence is kept')

# J by the syntax tree
jm = D / 'womdr/joint_main.py'
nodes, fn_nodes = [], []


def visit(node, inside):
    for ch in ast.iter_child_nodes(node):
        f = inside or isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef))
        if isinstance(ch, (ast.Import, ast.ImportFrom)):
            nodes.append(ch.lineno)
            if inside:
                fn_nodes.append(ch.lineno)
        visit(ch, f)


visit(ast.parse(jm.read_bytes().decode('utf-8')), False)
ok(all(9 <= k <= 23 or k in (218, 236, 274, 285, 289, 308) for k in nodes), 'J joint_main import nodes %s' % sorted(nodes))
ok(sorted(fn_nodes) == [218, 236, 274, 285, 289, 308], 'J joint_main in-function import nodes %s' % sorted(fn_nodes))
walk = re.search(r'\*\*joint 子进程：\*\*[^\n]*', OUT['ITEMS']).group(0)
named = [int(x) for x in re.findall(r'joint_main\.py:([\d, ]+)', walk)[0].replace(' ', '').split(',') if x] + \
        [int(x) for x in re.findall(r'`joint_main\.py:(\d+)` 的导入', walk)]
ok(named == [218, 236, 274, 285, 289, 308], 'J the r6 joint walk names %s' % named)
ok(walk.index('readings.py:83') < walk.index('joint_main.py:308'), 'J the walk puts readings.py:83 before joint_main.py:308')

# A: lines the new text cites that S47 did not anchor
A = [('womdr/wrappers.py', 91, "chk['max_abs_dH_vs_windows_csv_mm']"),
     ('womdr/wrappers.py', 97, "chk['max_abs_dHdel_vs_windows_csv_max_G_del_mm']"),
     ('womdr/wrappers.py', 292, 'def reconcile168(rows, S, T, mode):'),
     ('womdr/wrappers.py', 321, "'ok': dev <= TOL_SELF_RHO}"), ('womdr/wrappers.py', 322, 'ok &= dev <= TOL_SELF_RHO'),
     ('womdr/release.py', 74, 'def protected_locations(rel, cfg, mode):'),
     ('womdr/release.py', 287, 'def code_tree(pkg_root):'),
     ('womdr/release.py', 319, "if sorted(cfg.get('stages') or []) != sorted(MANDATORY_STAGES):"),
     ('womdr/release.py', 337, "raise ReleaseRefused('configured inputs differ from the final code manifest')"),
     ('cl298/cl298_core.py', 256, 'if workers > 1:'), ('cl298/cl298_core.py', 257, 'import multiprocessing as mp'),
     ('standin/real_preaccess.py', 102, "stage = 'preflight'"),
     ('womdr/arms.py', 106, 'y = np.stack([truth[w] for w in final])'),
     ('womdr/seed_main.py', 176, "raise Stop('source_shape'"), ('womdr/seed_main.py', 181, "raise Stop('source_identity'"),
     ('womdr/provider.py', 323, "raise Stop('native_path', 'native target not finite')"),
     ('frozen/cl485_core.py', 125, 'if not all(np.isfinite(v).all() for v in (traj, probs, y)):'),
     ('frozen/cl485_core.py', 139, 'or len(donors) not in (0,20) or not np.isfinite(donors).all():'),
     ('womdr/writers.py', 233, "writer.json('run/STOP.json', rec, 'KL')"),
     ('womdr/environment.py', 82, "tmp = os.environ.get('TMPDIR')")]
want = {x[66:]: x[:64] for x in lines(S / 'stage/dev33.tar.sha256') if len(x) > 66}
for rel, k, part in A:
    body = lines(D / rel)
    ok(k <= len(body) and part in body[k - 1], 'A %s:%d %r' % (rel, k, part[:50]))
for rel in sorted({a[0] for a in A}):
    ok(want.get(rel) == sha(D / rel), 'G dev33 member unchanged %s' % rel)

# X: citations, as in s41
r17 = '\n'.join(lines(S / 'records/SSH_r17_unitraj_constructors.txt'))
shown = {}
for name, key in (('base_dataset.py', 'base'), ('autobot_dataset.py', 'autobot')):
    t = re.search(r'== TEXT_BEGIN %s\n(.*?)== TEXT_END %s' % (key, key), r17, re.S).group(1)
    shown[name] = {int(m.group(1)) for m in re.finditer(r'^\s*(\d+)\|(?!<)', t, re.M)}
CITE = re.compile(r'([A-Za-z0-9_./\\]*[A-Za-z0-9_]\.py):(\d[\d, -]*)')
roots = (D / 'womdr', D, S / 'tests', R / 's11/tests', R, T5 / 'cl196_womd_probe_stage0')
for draft in (items, gaps, proc):
    seen_c = 0
    for m in CITE.finditer('\n'.join(lines(draft))):
        rel = m.group(1).replace('\\', '/')
        nums = []
        for part in re.findall(r'\d+(?:-\d+)?', m.group(2)):
            lo, _, hi = part.partition('-')
            nums.append((int(lo), int(hi or lo)))
        if rel in shown:
            good = all(k in shown[rel] for lo, hi in nums for k in range(lo, hi + 1))
        else:
            hit = [x / rel for x in roots if (x / rel).is_file()]
            good = bool(hit) and all(1 <= lo <= hi <= len(lines(hit[0])) for lo, hi in nums)
        seen_c += 1
        if not good:
            print('note unresolved | %s | %s' % (draft.name, m.group(0)))
            ok(False, 'X %s %s' % (draft.name, m.group(0)))
    ok(seen_c > 0, 'X %s: citations examined %d' % (draft.name, seen_c))
print('## review-fix drafts: compared %d, failed %d' % (n, failed))
sys.exit(1 if failed else 0)
