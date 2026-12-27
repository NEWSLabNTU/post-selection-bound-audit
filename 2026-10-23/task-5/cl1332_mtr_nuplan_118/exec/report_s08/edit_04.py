def edit(name, pairs):
    t = open(name, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    with open(name, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
edit('DRAFT.md', [
 ('`a477d4be81d4795f40a9545426a737cc1e4dba45ce239d11274f7f9493c31962` [C05]', '`a477d4be` [C05]'),
 ('`f28e461a1691dd37f4b0fc79b47d5da4bb9cdec95b527864e19e5bf2b59c3a45` [C06]', '`f28e461a` [C06]'),
 ('`2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f`|', '`2bb62b00` [C45]|'),
 ('`511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c`|', '`511899aa` [C46]|'),
 ('摘要 `1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db` [C07]。', '摘要 `1a24fe93` [C07]。摘要全文都在 `T5\\cl1332_mtr_nuplan_118\\exec\\report_s08\\DIGESTS_S08.txt` [C47]，本件只写前 8 位。'),
 ('全量比较 `723146766fa1d7af317dbdebaaa6d4e5528889c9fe42995e2c9077e34e9e34cf` [C40]，查因 `bbd8b1ede60ca02a65c416c1a8b556ea594d955003d94f9cf6839783866b5047` [C41]。', '全量比较 `72314676` [C40]，查因 `bbd8b1ed` [C41]。\n- 同名不带 `_r2` 的那份，是没过提交关口的第一次生成，没有交付；内容相同，只差摘要的写法 [N04]。'),
])
edit('build_report_s08.py', [("for k, v in {1: '分级说明'", "c.sha('C45', X / 's08_seed/jobs/prod_formal_s08.json', '2bb62b00')\nc.sha('C46', X / 's08_seed/jobs/prod_certificate_s08.json', '511899aa')\nc.sha('C47', HERE / 'DIGESTS_S08.txt')\nfor k, v in {1: '分级说明'")])
print('EDITED 4')
