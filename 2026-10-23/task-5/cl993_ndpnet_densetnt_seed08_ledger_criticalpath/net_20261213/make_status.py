"""Build the status note from template.md; every claim is checked here before it is written. Usage: python -B make_status.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; Q = B + 'net_20261213\\'; RR = B + 'n0_entry\\records\\'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
sha = lambda tag, rel: f'{tag} | sha | {rel} | {hashlib.sha256(P(rel).read_bytes()).hexdigest()}'
K = Q + r'outputs\NUMBERS_AFTER_DROP_01.txt'; A = RR + 'afterdrop_read118_01.txt'; D = RR + 'afterdrop_dense133_01.txt'; G = RR + 'afterdrop_host133_01.txt'; N = Q + r'records\state243_01.txt'; M = Q + r'records\ndp08_243_01.txt'
V = Q + r'records\ports_01.txt'; S06 = r'^28961202176 2026-12-07 11:22:51\.724223645 '; S07 = r'^28961202176 2026-12-09 01:36:13\.598498370 '
c = [out('C01', K, r'^118 shards done 16 of 36;'), out('C02', K, r'^118 last reading before the failures 2026-12-13T19:27:14\+08:00 first after 2026-12-13T19:41:54\+08:00$'),
     out('C03', K, r'^118 done shards whose check is rc=0 16 of 16$'),
     out('C04', D, r'full_densetnt_20261006/exit_code\.txt 0 2026-12-07 11:24:17'), out('C05', D, r'full_densetnt_20261007/exit_code\.txt 0 2026-12-09 01:37:31'), out('C06', D, r'full_densetnt_20261008/exit_code\.txt 0 2026-12-13 11:54:23'),
     out('C07', D, r'^\d+ [A-Za-z/]', 0), out('C08', N, r'^1015678 thsxw +Fri Dec 11 20:43:08 2026 '), out('C09', K, r'^243 NDPNet 08 windows 4935 of 5858 '),
     out('C10', K, r"^118 shards that ended after 18:24 \['20261006_s06', '20261006_s07', '20261007_s06', '20261007_s07'\]$"), out('C11', K, r'^gap end to next start 20261006_s07 20261006_s08 0:00:02$'), out('C12', K, r'^gap end to next start 20261007_s07 20261007_s08 0:00:02$'),
     out('C13', G, r'^ 766797 thsxw +Sun Dec 13 19:36:25 2026 .*tools/noise_share\.py '), out('C14', K, r'^watch 02 READ_FAILED lines 4 '), out('C15', K, r'first after 2026-12-13T19:41:54\+08:00$'),
     out('C16', K, r'^118 estimated end 2026-12-14T04:17:46\+08:00 to 2026-12-14T04:57:01\+08:00$'), out('C17', K, r'^118 free now 52\.9 GB at 2026-12-13T19:45:02\+08:00 slope -1\.85 GB/h '),
     out('C18', K, r'^118 free under 45 GB at about 2026-12-14T00:02:27'), out('C19', K, r'^118 free at the estimated end 35\.9 GB; floor 30$'),
     sha('C20', K), sha('C21', A), sha('C22', G), sha('C23', D), sha('C24', N), sha('C25', M),
     out('C26', V, r'^2026-12-13T19:49:44 port22 \d+ \S+ OPEN$', 6), out('C27', V, r'^2026-12-13T19:45:29 20225 NEWSLAB442$'),
     out('C28', D, S06), out('C29', RR + 'cl1092_readback06_final_01.txt', '^BEFORE ' + S06[1:]), out('C30', D, S07), out('C31', RR + 'cl1092_readback07_final_01.txt', '^BEFORE ' + S07[1:]),
     out('C32', D, r'^28961202176 2026-12-13 11:51:56\.3630237'), out('C33', RR + 'dense08_final_133_01.txt', r'^28961202176 2026-12-13T11:51:56\.3630237'), sha('C34', V),
     'N01 | nocode | 本会话这一轮的动作，以及没有另存的前几次端口测试', 'N02 | nocode | 推断与局限，依据写在同一条或相邻的条里']
tail = '```access\nREAD   | 118 | /home/thsxw/dense_n1zero118_20261213\nREAD   | 133 | /var/tmp/thsxw_dense08_root_20261211\nREAD   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203\n' \
       'READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211\nWRITE  | pc  | ' + B + '*\n```\n\n```claims\n' + '\n'.join(sorted(c)) + '\n```'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
