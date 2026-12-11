"""CL436 supplement 12: revision 3 of the stop report's body (revision 2 was never assembled), as new files.

Why: the body says that 13 of the 287 listed boundary leaves held a non-zero value on dev32. 13 is the count of item 2
alone (records/X03: item2_old_value_nonzero); item 1's leaf held 4. The number is recounted here from
tests/t33_boundary_leaves.py. One phrase on where the sequences put temporary files is made exact. Nothing else changes.
The assembler writes the report under the r2 name, as revision 2 would have.
"""
import difflib
import importlib.util
import json
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent.parent


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sub(text, old, new):
    need(text.count(old) == 1, 'anchor %r' % old[:60])
    return text.replace(old, new)


sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('leaves', str(S / 'tests/t33_boundary_leaves.py'))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
rows = [(rel, path, json.loads(old)) for rel, (_, listed) in mod.LEAVES.items() for path, old in listed]
seed = sum(1 for rel, _, old in rows if '/seed/' in rel and old != 0)
site = sum(1 for rel, _, old in rows if '/joint/' in rel and old != 0)
print('listed leaves', len(rows), '| non-zero on dev32', seed + site, '| seed files', seed, '| site means', site)

src = (S / 'src/STOP_BODY_12_ITEM_J_r2.md').read_text(encoding='utf-8')
body = sub(src, '其中 13 个在 dev32 上写的是非零值。',
           '其中 %d 个在 dev32 上写的是非零值（站点均值 %d 个，种子文件 %d 个）。' % (seed + site, site, seed))
body = sub(body, '只写任务目录下的新路径。', '只写任务目录下的新路径，临时文件在任务已有的 `tmp` 目录。')
body = sub(body, '只更正其中对扫描 OVERWRITE 命中数的说明，并相应补记经过。',
           '更正其中两个计数（扫描的 OVERWRITE 命中数、第 4 节第 1 条的非零叶数）和一处临时目录的说法，并补记经过。')
body = sub(body, '而它自己的附录是 2 处。发送前发现，另存本版，未改原件。',
           '而它自己的附录是 2 处；又把非零叶数写成只属于第 2 项的 13（我在对话里也这样报过一次）。发送前发现，另存本版，未改原件。')
asm = (S / 'check/s06_assemble_stop_r2.py').read_text(encoding='utf-8')
asm = sub(asm, "'src/STOP_BODY_12_ITEM_J_r2.md'", "'src/STOP_BODY_12_ITEM_J_r3.md'")
asm = sub(asm, "'S05_scan_final_r2.txt'", "'S05_scan_final_r3.txt'")

out = [(S / 'src/STOP_BODY_12_ITEM_J_r3.md', body), (S / 'check/s06_assemble_stop_r3.py', asm)]
need(not any(p.exists() for p, _ in out), 'output exists')
for p, text in out:
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
sys.stdout.writelines(difflib.unified_diff(src.splitlines(True), body.splitlines(True), 'body r2', 'body r3', n=0))
