import json
from pathlib import Path
S = Path(__file__).resolve().parents[1]
d = S / 'report/DRAFT_r1.md'
t = d.read_text(encoding='utf-8')
for a, b in (('- 08:52 时，07 一个进程占 64 GiB [C85]。两颗同时跑，合起来会超过主机内存。', '- 一部分跑到最后，07 一个进程占到 64 GiB [C85]，06 占到 62.8 GiB [C98]。两个都到尾段就放不下。'),
             ('PART_00 的结果保留，不重算。', 'PART_00 和 PART_01 的结果保留，不重算；PART_01 用的是同一份程序和清单，照样要过 F1 的逐位核对。'),
             ('，所以没有 08:40:29 那一条的原文；当时的主机内存也没有记录。', '，所以没有 08:40:29 那一条的原文；前两次被终止时的主机内存也没有记录。内核那 2 个计数是累计值，起跑前没有记底数。第二次被终止时，按同样的进度推，两颗占的内存和第三次相近 [N06]，所以第二次为什么没撑住、第三次撑住了，没有查清。')):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
d.write_bytes(t.encode())
p = S / 'report/build_supp01.py'
s = p.read_text(encoding='utf-8')
a = "c_sha('C95', mem)\n"
assert s.count(a) == 1
s = s.replace(a, a + "c_line('C96', mem, '2026-12-24T10:12:57+08:00 PART_01 exit 0 waits 0 failures 2')\nc_line('C97', mem, 'CAUSE_END s06 PAUSED before PART_02')\n"
              "c_line('C98', mem, '10:10:48 s07_GiB 39.3 s06_GiB 62.8 ')\nc_line('C99', mem, '10:12:19 s07_GiB 39.2 s06_GiB 62.7 MemFree: 0.8 MemAvailable: 7.5 ')\n")
a = "('N05', '对扫描输出的归类说明')"
assert s.count(a) == 1
s = s.replace(a, a + ", ('N06', '由第三次的内存记录和 07 各部分的起止时间推出，不是当时的读数')")
a = "took = lambda q: '%s / %s' % (hm(q['est']), hm(int((ts(q['parts'][-1][0]) - ts(q['t0'])).total_seconds())))\n"
assert s.count(a) == 1
s = s.replace(a, "took = lambda q: '%s / %s' % (hm(q['est']), hm(int(sum((ts(x[0]) - ts(q['last'][x[1]])).total_seconds() for x in q['parts']))))          # the attempts that ended well\n")
a = "    if len(q['parts']) != parts:\n"
assert s.count(a) == 1
s = s.replace(a, "    q['last'] = {k: v for v, k in re.findall(r'^(\\S+) (PART_\\d\\d) try ', t, re.M)}\n" + a)
p.write_bytes(s.encode())
(S / 'report/THIRD.json').write_bytes(json.dumps({
    'THIRD_ROW': '|3|09:24:45|10:12:57|算完 [C96]|',
    'THIRD_END': '它没有被终止，10:12:57 算完；我事先放的暂停标记让它停在 PART_02 之前，没有第四次 [C96][C97]。',
    'THIRD_PROOF': '- 第三次每 5 秒记了一次内存 [C95]：两颗合计最多 102.1 GiB [C98]，主机可用内存最低只剩 7.5 GiB [C99]，也差一点用完。'}, ensure_ascii=False, indent=1).encode())
