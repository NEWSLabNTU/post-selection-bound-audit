def sub(p, pairs):
    s = open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:60], s.count(a))
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='').write(s)


sub('src/preflight_b_r3.py', [
    ("EXPECTED = {'positive': 6, 'neg_load': 5, 'neg_mask': 5, 'neg_guard': 1}", "EXPECTED = {'positive': 5, 'neg_load': 4, 'neg_mask': 5, 'neg_guard': 1}"),
    ("    consumed = PV.consume_attempt\n", ""), ("    del consumed\n", ""),
    ("  6 annotations() is not called; the annotation file is guarded.\n",
     "  6 annotations() is not called; the annotation file is guarded as soon as the release names it (the folder from the start);\n"
     "  7 this file is the main program and imports wmo_label as a module; it has itself imported argparse copy json os pickle\n"
     "    sys traceback types, numpy and wmo_common before run() starts (wmo_label imports the last two first as well).\n"),
])
sub('src/wmo_start_common.sh.in', [
    ('  for i in $(seq 1 100); do wmo_is_label "$pid" > "$EV/.p" && break; sleep 0.1; done\n  mv "$EV/.p" "$EV/PROCESS.txt"; cat "$EV/PROCESS.txt"\n',
     '  for i in $(seq 1 100); do p=$(wmo_is_label "$pid") && break; sleep 0.1; done\n  echo "$p" | tee "$EV/PROCESS.txt"\n'),
    ('  local pid=$1 rc i loop\n', '  local pid=$1 rc i loop p=\n'),
])
