"""Builds tools/test_n2_job.py from the main job's stand-in test (the 31 cases that passed there), changed to the N2 job; every replacement must match the given number of times."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]; t = (H.parent / 'dense_main118/tools/test_main_job.py').read_bytes().decode()
R = [('"""PC test of main_job.sh with stand-ins. Usage: python -B test_main_job.py <work folder, new>', 1, '"""PC test of n2zero_job.sh with stand-ins, made from test_main_job.py. Usage: python -B test_n2_job.py <work folder, new>'), ('main_job.sh', 7, 'n2zero_job.sh'), ('check_main.py', 5, 'check_n2.py'), ('total_main.py', 2, 'total_n2.py'),
     ("OLD = T + 'WAIT_START first pid 1\\n' + T + 'LANE_END gpu0 densetnt rc=8\\n' + T + 'LANE_END gpu1 ndpnet rc=8\\n' + T + 'ALL_END densetnt rc=8 ndpnet rc=8 tables rc=not_run; nothing else is started\\n'\nRES = OLD + T + 'WAIT_START resume pid 2\\n'; L0, L1 = T + 'LANE_END gpu0 densetnt rc=0\\n', T + 'LANE_END gpu1 ndpnet rc=0\\n'", 1,
      "OLD = T + 'JOB_START session a pid 1\\n' + T + 'LANE_END gpu0 rc=0\\n' + T + 'LANE_END gpu1 rc=9\\n' + T + 'JOB_END lanes rc 0 9 shards done 4 of 36 total rc=not_run\\n'\nRES = OLD + T + 'JOB_START session b pid 2\\n'; L0, L1 = T + 'LANE_END gpu0 rc=0\\n', T + 'LANE_END gpu1 rc=0\\n'"),
     ("T + 'WAIT_START resume pid 3\\n'", 1, "T + 'JOB_START session c pid 3\\n'"), ("df=79000000000, done=(), spoil=False", 1, "df=79000000000, done=(), spoil=False, main=None, off='nothing'"),
     ("    for d in done: (J / 'done' / d).write_bytes(b'before x\\n')\n", 1, "    for d in done: (J / 'done' / d).write_bytes(b'before x\\n')\n    M = C / 'M'; (M / 'done').mkdir(parents=True); (M / 'job.log').write_bytes(log.encode()); [(M / f'runs/card_{g}_a').mkdir(parents=True) for g in ('gpu0', 'gpu1')]\n    for d in ALL if main is None else main: (M / 'done' / d).write_bytes(f'2026 {P(M)}/runs/{d}_x_a1\\n'.encode())\n"),
     ('if [ "$n" = n0_ledger_r4.py ]; then while', 1, 'case "$n" in n0_ledger*) while'), ('>> {P(C)}/live.txt; fi\\necho "stand-in $n"\\n', 1, '>> {P(C)}/live.txt ;; check_n2.py) o=${{@: -1}}; v=0; case "$o" in *{off}*) v=5 ;; esac; echo "  \\\\"rows_not_equal\\\\": $v," > "$o" ;; esac\\necho "stand-in $n"\\n'),
     ("f'J={P(J)}; Z={P(Z)}; C={P(C / \"full.log\")}'", 1, "f'J={P(J)}; M={P(C / \"M\")}; Z={P(Z)}'"), ("S0=/s0; D=/weights", 1, "D=/weights"),
     ("[x for x in calls(C) if x.startswith('n0_ledger')]", 1, "[x for x in calls(C) if x.startswith('n0_ledger') and 'drymain_' not in x]"), ("{'main:0'}", 1, "{'N2:0 --equal-to'}"), ("r'--arms (.*?) --windows'", 1, "r'--arms (.*?) /?\\S* ?--windows'"),
     ("(39, {'densetnt'}, {'none'}), (len(k), {x.split()[1] for x in k}, ", 1, "(39, {'20261006', '20261007', '20261008'}, {'none'}), (len(k), {x.split()[1] for x in k}, "),
     ('29999999999', 4, '7999999999'), ("b'30000000000\\n'", 1, "b'8000000000\\n'"), ("n0_ledger_r4.py*20261006_s03", 2, "n0_ledger_r6.py*20261006_s03"),
     ("C = make('cpu_bits', done=ALL[:34], bad='check_n2.py*dry_*) exit 3 ;;'); rc, o = go(C); case('25_cpu_rows_may_differ_in_bits', 'JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0', end(o))", 1,
      "C = make('dry_bad', done=ALL[:34], bad='check_n2.py*dry_*) exit 3 ;;'); rc, o = go(C); case('25_a_failed_dry_run_stops', (3, 'JOB_END dry run rc=3'), (rc, end(o)))"),
     ("\n\nprint('SOURCE'", 1, '''


def t_gate():
    C = make('pairs', done=ALL[:30]); rc, o = go(C); e = ent(C); case('30_each_shard_against_its_own_main_shard', [P(C / f'M/runs/{tag(x)}_x_a1/main_0.sqlite') for x in e if '_s' in tag(x)], [re.search(r'--equal-to (\\S+)', x).group(1) for x in e if '_s' in tag(x)]); case('31_card_check_against_the_main_job_card_rows', [P(C / f'M/runs/card_{g}_a/main_0.sqlite') for g in ('gpu0', 'gpu1')], sorted(re.search(r'--equal-to (\\S+)', x).group(1) for x in e if tag(x).startswith('card_')))
    case('32_dry_main_then_dry', True, 'drymain_' in calls(C)[0] and calls(C)[0].startswith('n0_ledger_r4.py') and calls(C)[0].endswith('card=none') and 'drymain_' in re.search(r'--equal-to (\\S+)', e[0]).group(1)); case('33_no_hit_logged_when_all_equal', 0, o.count('GATE_V_HIT'))
    C = make('hit', done=ALL[:30], off='20261008_s07'); rc, o = go(C); case('34_rows_not_equal_in_a_shard_are_logged_and_the_job_goes_on', (1, 'JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0'), (o.count('GATE_V_HIT 20261008_s07'), end(o)))
    C = make('card_hit', done=ALL[:30], off='card_gpu0'); rc, o = go(C); case('35_rows_not_equal_in_the_card_check_stop_it', (0, 6), (len([x for x in ent(C) if x.endswith(G0) and '_s' in tag(x)]), int(re.search(r'LANE_END gpu0 rc=(\\d+)', o).group(1))))
    C = make('bad_lane', log=RES + T + 'LANE_END gpu0 rc=3\\n' + T + 'LANE_END gpu1 rc=9\\n', cap=5); rc, o = go(C); case('36_a_main_lane_that_did_not_end_well_does_not_count', (['dry'], 'JOB_END lanes rc 23 23 shards done 0 of 36 total rc=not_run'), ([tag(x) for x in ent(C)], end(o)))
    C = make('late_shard', done=ALL[:35], main=ALL[:35]); n = []
    def late(c): until(lambda d: b' WAIT_MAIN 20261008_s11' in (d / 'now.txt').read_bytes(), stop=False)(c); time.sleep(2); n.append(len([x for x in ent(c) if '_s' in tag(x)])); (c / 'M/done/20261008_s11').write_bytes(b'2026 /late/run\\n')
    rc, o = go(C, during=late); case('37_waits_for_the_main_shard', ([0], 'JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0'), (n, end(o)))


print('SOURCE\''''), ("(t_good, t_wait, t_stop, t_fail)", 1, "(t_good, t_wait, t_stop, t_fail, t_gate)")]
for a, n, b in R: assert t.count(a) == n, (t.count(a), a[:100]); t = t.replace(a, b)
compile(t, 't', 'exec'); (H / 'tools/test_n2_job.py').open('xb').write(t.encode()); print('ok')
