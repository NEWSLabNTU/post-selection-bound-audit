import sys
from pathlib import Path
R = {
 'walk_body_1.md': [
  ("外加放行期已过；打开前 | 无；过期要重签、换目录、重跑免标签那一遍 |", "外加放行期已过 {{L parent41.py | rel = c.release(path, expected)}}；打开前 | 无；过期要重签、换目录、重跑免标签那一遍 |"),
  ("程序不管这一步：直接给 `P all` 也会照跑 |", "程序不管这一步：直接给 `P all` 也会照跑 {{L parent41.py | for name in STEPS if what == 'all' else (what,):}} |"),
  ("| 53a | 第 22 步之前 | 没有 `ACCESS` |", "| 53a | 第 22 步之前 | 没有 `ACCESS` {{L parent41.py | begun = r.path('ACCESS', int(name)).exists()}} |"),
  ("| 53d | 合并中途 | 半个 `joint/a01` |", "| 53d | 合并中途 | 半个 `joint/a01` {{L parent41.py | return finish(r, start(r, 'joint', 'joint41.py', *args))}} |"),
 ],
 'walk_body_2.md': [
  ("能估：F 约 55 GB，盘闲时约 10 分钟；没有实测 |", "能估：F 约 55 GB，盘闲时约 10 分钟 {{E records/final_numbers/time_numbers.txt | EXTRAPOLATED at 94 MB/s with nobody else on the disk}}；没有实测 |"),
  ("**三颗都没放行过却得 1，要当新事报** |", "**三颗都没放行过却得 1，要当新事报** {{L joint41.py | p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_extra42.py'), str(folder)]}} |"),
  ("而拟合自己有 12 GB 的上限 | 超过上限：再停一次，F 若已封存，可以不带 C 放行；", "而拟合自己有 12 GB 的上限 {{L fit29/cl298_core.py | RSS_LIMIT_GB = 12.0}} | 超过上限：再停一次；`F_product` 已经封存的，还可以不带 C 放行，没有封存的就再没有能往下走的话；"),
  ("`unexpected` 停法 |", "`unexpected` 停法 {{L seed41.py | s.wait('unexpected', ('end',), fault=c.fault(e))}} |"),
  ("| 25 | 写 `ACCESS` 时盘坏，改名放到一边也失败（第 22 步） |", "| 25 | 写 `ACCESS` 时盘坏，改名放到一边也失败（第 22 步） {{L store41.py | def aside(p):}} |"),
  ("5 GB 和 1 GB 两条提醒。", "5 GB 和 1 GB 两条提醒 {{L parent41.py | if not full and c.free_gb(r.root) < 1:}}。"),
  ("|`/mnt/evo`：解释器、标签文件、备用目录都在上面|", "|`/mnt/evo`：解释器、标签文件、备用目录都在上面 {{E RELEASE_DRAFT_MTR_WOMD_20261224.json | \"converted_root\":\"/mnt/evo/thsxw/womd_eval/formal_v1/converted\"}}|"),
  ("06 的两处旧目录|", "06 的两处旧目录 {{E RELEASE_DRAFT_MTR_WOMD_20261224.json | \"root\":\"/home/thsxw/cl1284_mtr06_gpu0/formal\"}}|"),
  ("|标签文件在 `/mnt/evo`，那块盘的快慢没有量过|", "|标签文件在 `/mnt/evo`，那块盘的快慢没有量过 {{E RELEASE_DRAFT_MTR_WOMD_20261224.json | \"path\":\"/mnt/evo/thsxw/womd_probe/raw/causal_labels.tfrecord\"}}|"),
  ("或 06 起跑被拒|没有 `ACCESS_20261006`|没有|", "或 06 起跑被拒|没有 `ACCESS_20261006` {{L parent41.py | begun = r.path('ACCESS', int(name)).exists()}}|没有|"),
  ("改名成 `.part` 的半份，`ACCESS` 不在|", "改名成 `.unfinished_1` 的半份 {{L store41.py | os.rename(p, p.with_name('%s.unfinished_%d' % (p.name, k)))}}，`ACCESS` 不在|"),
  ("或进程死在 `F_product` 之前|有 `ACCESS`，没有 `F_product`|", "或进程死在 `F_product` 之前|有 `ACCESS`，没有 `F_product` {{L parent41.py | 'spare_disk_absent' if r.spare and not r.records(int(name), True).is_dir() else 'attempt_consumed')}}|"),
  ("|06 交接，07 起跑被拒|没有 `ACCESS_20261007`|", "|06 交接，07 起跑被拒|没有 `ACCESS_20261007` {{L parent41.py | begun = r.path('ACCESS', int(name)).exists()}}|"),
  ("要不要跑，由统筹定。", "要不要跑，由统筹定 {{N 建议补跑的清单，不是对程序的断言}}。"),
 ],
 'evi_body.md': [
  ("`F_decision`、无标签输入里的速度|", "`F_decision` {{L check_records42.py | F_decision=['projection', 'residual_N6_mm', 'residual_S_mm', 'replaceable', 'axis', 'fold'])}}、无标签输入里的速度|"),
  ("里还留着“还没有签”的旧注释。", "里还留着“还没有签”的旧注释 {{L projection39.py | (275fcb66 when this was written; not signed yet)}}。"),
 ],
}
bad = 0
new = {}
for name, pairs in R.items():
    t = Path(name).read_text('utf-8')
    for a, b in pairs:
        n = t.count(a); bad += n != 1
        print('observed', n, 'expected 1', '' if n == 1 else 'WRONG', '|', name, '|', a[:46])
        t = t.replace(a, b, 1) if n == 1 else t
    new[name] = t
if bad: sys.exit('nothing written')
for name, t in new.items(): Path(name).write_text(t, 'utf-8', newline='\n')
print('written')
