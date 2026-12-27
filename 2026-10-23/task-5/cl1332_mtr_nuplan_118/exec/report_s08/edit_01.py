import io
def edit(name, pairs):
    t = open(name, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    with open(name, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
edit('DRAFT.md', [
 ('- 三颗是同一个量级。08 保留六条的最大差比另两颗大，其余多数项在两颗之间或相近 [N03]。', '- **08 的尾巴比另两颗重一些。** 首选差超过 1 毫米的动作 08 有 36 个 [C08]，07、06 是 13 个和 15 个 [C21][C20]；几项最大差也都是 08 最大。256 万个动作里仍是极少数，原因在下一节查明 [N03]。'),
 ('GPU1 上一直有另一位用户的任务，这很可能是主要原因；影响多大没有单独量过 [N03]', '查因期间我每 20 分钟看一次，每次 118 上都有另一位用户的任务，这很可能是主要原因；影响多大没有单独量过 [N03]'),
 ('12-25 21:50:56 → 12-26 01:20:54 [C03]', '12-25 21:50:56 → 12-26 01:20:54 [C03][C42]'),
 ('12-26 01:20:54 → 14:07:44 [C04]', '12-26 01:20:54 → 14:07:44 [C04][C43]'),
 ('**放不下，要先定放哪里** [N04]', '**拷进去就会跌破这条线，要先定放哪里** [N04]'),
 ('（昨天已报）', '（总交付里报过）'),
 ('凭的是昨天两张卡逐字节相同的那次对照', '凭的是 12 月 25 日两张卡逐字节相同的那次对照'),
])
edit('build_report_s08.py', [
 ("r'^2026-12-2(5T21:50:56\\+08:00 start prod_formal_s08 waits 0 failures 0 second_card_mib 0)$')", "r'^2026-12-25T21:50:56\\+08:00 start prod_formal_s08 waits 0 failures 0 second_card_mib 0$')\nc.out('C42', LOG, r'^2026-12-26T01:20:54\\+08:00 end prod_formal_s08 rc 0$')\nc.out('C43', LOG, r'^2026-12-26T14:07:44\\+08:00 end prod_certificate_s08 rc 0$')"),
 ("r'^2026-12-26T(01:20:54\\+08:00 start prod_certificate_s08 waits 0 failures 0 second_card_mib 8192)$'", "r'^2026-12-26T01:20:54\\+08:00 start prod_certificate_s08 waits 0 failures 0 second_card_mib 8192$'"),
 ("r'^(RECOUNT PASS \\[\\])$'", "r'^RECOUNT PASS \\[\\]$'"),
 ("r'^2026-12-26T14:(38:26\\+08:00 FULL_EXIT 0)$'", "r'^2026-12-26T14:38:26\\+08:00 FULL_EXIT 0$'"),
 ("r'^2026-12-26T(21:44:32\\+08:00 CAUSE_END s08 JUDGE_EXIT 0)$'", "r'^2026-12-26T21:44:32\\+08:00 CAUSE_END s08 JUDGE_EXIT 0$'"),
 ("LOG = R / 'score_gates_lookc_cert08_after_26141052.txt'\nLOG = LOG if LOG.is_file() else sorted(R.glob('score_gates_lookc_cert08_after_*.txt'))[0]", "LOG = R / 'score_gates_lookc_cert08_after_26141049.txt'"),
 ("not f8['kept_max_mm'] > max(s[7]['kept_max_mm'], s[6]['kept_max_mm'])", "not all(f8[k] > max(s[7][k], s[6][k]) for k in ('kept_max_mm', 'all64_max_mm', 'top1_max_mm', 'top1_same_number_max_mm')) or [s[i]['top1_above_1mm'] for i in (8, 7, 6)] != [36, 13, 15]"),
])
print('EDITED')
