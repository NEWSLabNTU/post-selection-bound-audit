"""CL436 supplement 12: create the rule 13 stop report at the task root, exclusively; never overwrites."""
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent.parent
OUT = S.parent / 'STOP_REPORT_CL436_SUPPLEMENT_12_RULE13.md'
FENCE = '~~~~~~'
PARTS = [('附一：逐条清单（命令、范围、输出里出现了什么）', 'S13_rule13_table_r2.txt'),
         ('附二：其它形式与读到裁定之后的调用', 'S12_rule13_other_forms.txt'),
         ('附三：241 上的状态', 'SSH_r09_state_at_rule13.txt'),
         ('附四：破坏性命令扫描原始输出', 'S14_scan_final_r2.txt')]
ONLY_PATH = ('S09_rule13_inventory.txt', 'S09_rule13_inventory_r2.txt', 'S10_rule13_resolve.txt', 'S11_rule13_outputs.txt',
             'S13_rule13_table.txt', 'D04_s09_vs_r2.diff')


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


need(not OUT.exists(), 'output exists')
text = (S / 'src/STOP_BODY_12_RULE13_r2.md').read_text(encoding='utf-8').rstrip('\n') + '\n\n---\n\n## 未内嵌的记录\n\n'
for name in ONLY_PATH:
    text += '- `s12\\records\\%s` `%s`\n' % (name, hashlib.sha256((S / 'records' / name).read_bytes()).hexdigest())
for title, name in PARTS:
    raw = (S / 'records' / name).read_bytes()
    body = raw.decode('utf-8', 'replace').replace('\r\n', '\n').rstrip('\n')
    need(FENCE not in body, 'fence inside ' + name)
    text += '\n## %s（`s12\\records\\%s`，`%s`）\n\n%stext\n%s\n%s\n' % (
        title, name, hashlib.sha256(raw).hexdigest(), FENCE, body, FENCE)
data = text.encode('utf-8')
with open(str(OUT), 'xb') as f:
    f.write(data)
need(OUT.read_bytes() == data, 'written bytes differ')
print(hashlib.sha256(data).hexdigest(), len(data), OUT.name)
