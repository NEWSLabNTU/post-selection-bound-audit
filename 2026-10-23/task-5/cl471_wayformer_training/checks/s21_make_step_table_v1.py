"""CL583 section 2: build records/s21_step_table_final.md from records/s20_step_table_final.md by asserted insertions only:
the reading sentence in row S1, and known-defect rows K10-K12 (R5-1, R5-3, R5-4) after row K9.  Everything else byte for byte.
Writes records/s21_step_table_s20_s21.diff.  The whole table is not checked again (CL583 section 2); the inserted citations are checked by
checks/s21_check_step_table_v1.py."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
SRC, DST = 'records/s20_step_table_final.md', 'records/s21_step_table_final.md'
data = (H / SRC).read_bytes()
assert hashlib.sha256(data).hexdigest() == 'd2461873ee4d5b94e4e8acb676d848451f30d0429b00fca4a5f2696a8a8bdfb7'
text = data.decode('utf-8')
before = text
RULING = '..\\cl583_cl471_r5_final\\RULING_CL471_R5_FINAL_NO_R6.md'


def once(old, new):
    global text
    assert text.count(old) == 1, (old[:60], text.count(old))
    text = text.replace(old, new)


once('# 步骤表（定稿 s20）：从切换之前的只读核对到三颗种子各自的第一训练步\n',
     '# 步骤表（定稿 s21）：从切换之前的只读核对到三颗种子各自的第一训练步\n\n'
     '本文件只在 records\\s20_step_table_final.md 上加了 CL583 要的两处（由 checks\\s21_make_step_table_v1.py 生成）：S1 的读法一句；'
     '第 5 节 K10–K12 三行（R5-1、R5-3、R5-4 记入已知缺陷）。其余逐字节相同，未再核全表（`' + RULING + ':43`«不必再核全表»）。\n')
once('| S1 | 发送解除 r5：全部检查、等待核对放在最后，然后改名 |',
     '| S1 | 发送解除 r5：全部检查、等待核对放在最后，然后改名。**读法：以最后一个词为准（RELEASED / RELEASE_REFUSED / RELEASE_UNCONFIRMED），'
     '不以 CHECKS_OK 为准**（`' + RULING + ':43`«读输出的人以最后一个词为准»）；CHECKS_OK 印在读 3 之前，读 3 仍可能拒绝（第 5 节 K12） |')
lines = text.split('\n')
k9 = [i for i, x in enumerate(lines) if x.startswith('| K9 |')]
assert len(k9) == 1
new_rows = [
    '| K10 | （CL583 已接受的残余，审读 R5-1）quiet 先读状态、再列子进程，两次读不在同一刻（`remote\\release_hold_r5.sh:191`«s=$(awk \'{print $3}\' "/proc/$1/stat" 2>/dev/null)»、'
    '`remote\\release_hold_r5.sh:192`«kids=$(pgrep -P "$1")»）；被杀的 nvidia-smi 恰在两次读之间死掉并被收走、守护随后停顿到读 2 与读 3 都过去才写出错误行时，r5 会改名。'
    '与 K3 同一量级，不出 r6、不加上下文切换计数（`' + RULING + ':33`«R5-1 与 R5-3 归入 CL580 第 2 节已接受的那一类剩余»） | `' + RULING + ':36`«你也没能复现» | '
    '若真在那时放行而驱动真坏：`freeze_overdue` 或 `launch_overdue`（`checks\\s19_watch_alarm_v3_1.py:206-209`«out.add(\'freeze_overdue\')»） |',
    '| K11 | （CL583 已接受的残余，审读 R5-3）读 3 到改名不是一瞬，而是几毫秒：读 3 之后还有两次 date 与一行输出，然后才改名（`remote\\release_hold_r5.sh:392`«fresh_waiting "$NEWLOG" 3»、'
    '`remote\\release_hold_r5.sh:394`«mv -T -n -- "$HOLD" "$RELEASED"»） | `' + RULING + ':33`«写进已知缺陷» | 同 K10 |',
    '| K12 | （CL583 不改，审读 R5-4）CHECKS_OK 印在读 3 之前（`remote\\release_hold_r5.sh:391`«echo "CHECKS_OK"»），读 3 拒绝时记录里会先见 CHECKS_OK、后见 RELEASE_REFUSED；'
    '读法见 S1：以最后一个词为准 | `' + RULING + ':43`«R5-4（`CHECKS_OK` 先于第三次读打印）与 K9（拒绝时不印年龄）不改» | 不适用 |',
]
lines[k9[0] + 1:k9[0] + 1] = new_rows
text = '\n'.join(lines)
assert '\r' not in text
with open(H / DST, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
d = list(difflib.unified_diff(before.splitlines(), text.splitlines(), SRC, DST, lineterm='', n=0))
with open(H / 'records/s21_step_table_s20_s21.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(d) + '\n')
print('GENERATED %s %s added=%d removed=%d' % (hashlib.sha256(text.encode('utf-8')).hexdigest(), DST,
                                              sum(1 for x in d if x.startswith('+') and not x.startswith('+++')),
                                              sum(1 for x in d if x.startswith('-') and not x.startswith('---'))))
