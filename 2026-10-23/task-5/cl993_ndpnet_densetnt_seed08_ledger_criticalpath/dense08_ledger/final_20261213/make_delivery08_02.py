"""Append access and claims blocks to template_02.md. Usage: <python> -B make_delivery08_02.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parents[1]; B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'
R, K = r'n0_entry\records\dense08_final_133_01.txt', r'dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt'
def line(tag, rel, text, pre=''):
    hits = [i for i, x in enumerate((CP / rel.replace('\\', '/')).read_text(encoding='utf-8').splitlines(), 1) if text in x and x.startswith(pre)]
    assert len(hits) == 1, (tag, hits)
    assert '"' not in text and '|' not in text
    return f'{tag} | line | {B}{rel} | {hits[0]} | contains "{text}"'
c = [line('C01', R, 'exit_code.txt: 0'), line('C02', R, 'finished_at.txt: 2026-12-13T11:54:23+08:00'), line('C03', R, '2026-12-13T01:42:57.787313+08:00'),
     line('C04', R, 'est_end', '99:') if False else None]
txt = (CP / R.replace('\\', '/')).read_text(encoding='utf-8')
c = [x for x in c if x]
F16 = r'^16:.* READING .*final.*windows.: 5858, .rows.: 3299254, '
FS = r' thsxw users 28961202176 |^28961202176 2026-12-13T11:51:56'
def out(tag, rel, rx, n):
    assert '"' not in rx and '|' not in rx
    got = len(re.findall(rx, (CP / rel.replace('\\', '/')).read_text(encoding='utf-8'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {B}{rel} | regex {rx} | exactly {n}'
c += [out('C04', R, F16, 1), out('C05', R, r'^28961202176 2026-12-13T11:51:56\S* /var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008/predictions\.sqlite', 1),
      out('C06', K, r"^PASS metadata checkpoint_sha256: observed '205d819a7d18\w+' expected '205d819a7d18", 1),
      out('C07', K, r"^PASS metadata action_table_sha256: observed '7ebad77db0aa\w+' expected '7ebad77db0aa", 1),
      out('C08', K, r"^PASS metadata adapter_sha256: observed 'cbe4d07fa950\w+' expected 'cbe4d07fa950", 1),
      out('C09', K, r'^  remote PASS (rows for the first window: observed 962 expected 962)$', 1), out('C10', K, r'^RESULT PASS$', 1),
      out('C11', R, r'^0, NVIDIA GeForce RTX 5090, 24 MiB, 0 %$', 1), out('C12', R, r'^18:\S+ EXIT 0 DONE$', 1),
      out('C13', R, r'^/ +1967317549056 1665692119040 201615609856$', 2) , out('C14', R, r'^/mnt/p5plus +983349346304 +892605206528 +80725331968$', 1),
      f'C15 | sha | {B}{R} | {hashlib.sha256(txt.encode() if False else (CP / R.replace(chr(92), "/")).read_bytes()).hexdigest()}',
      f'C16 | sha | {B}{K} | {hashlib.sha256((CP / K.replace(chr(92), "/")).read_bytes()).hexdigest()}',
      out('C17', r'dense_s0pre118\rows\s0_meta_20261007.json', r'^ .adapter_sha256.: .68cce20c5e9f', 1),
      out('C18', r'dense08_ledger\final_20261213\entry_s08_vs_0607.diff', r'^53c53$', 1),
      line('C19', 'DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md', '答复 05 另外认可 entry_s08'),
      'N01 | nocode | 本会话自己建的窗口；随跑程序的退出记录见 C12', 'N02 | nocode | CL1067 由科研（8）写给 MTR 那条线；本会话只说明读回已完成',
      'N03 | nocode | 本会话在 133 上的动作只有账本前向、读回和只读查询']
body = (H / 'template_02.md').read_bytes().decode(); assert '\r' not in body
body += '## 5. 记录\n\n- 运行目录读取记录：`' + R + '` [C15]。\n- 本机核对输出：`' + K + '` [C16]。\n\n'
body += '```access\nREAD   | pc  | ' + B[:-1] + '\nWRITE  | pc  | ' + B + '*\n```\n\n```claims\n' + '\n'.join(sorted(c)) + '\n```\n'
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body))
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags))
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
