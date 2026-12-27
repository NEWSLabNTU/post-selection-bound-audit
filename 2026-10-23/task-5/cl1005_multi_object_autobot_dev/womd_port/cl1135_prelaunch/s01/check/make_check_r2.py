t = open('check/check_s01.py', encoding='utf-8').read()
for a, b in [("usage: check_s01.py FETCHED_DIR", "P-1 to P-3 and Q-1 from the first run (s01), P-4 to P-9 from the second (s02).\nusage: check_s02.py FETCHED_S01 FETCHED_S02"),
             ("R = sys.argv[1]\n", "R = sys.argv[1]\nR2 = sys.argv[2]\n"), ("open('stage/' + n, 'rb')", "open(('stage/' if n == 'preflight_b_r3.py' else 'stage_r2/') + n, 'rb')"), ("D = W + '/cl1135/s01'", "D = W + '/cl1135/s02'"),
             ("# unit cases of P-5 to P-7\n", "R, log = R2, open(os.path.join(R2, 'chain.log'), encoding='utf-8').read()\neq('second chain reached its end', 1, len(re.findall(r' chain end$', log, re.M)))\n# unit cases of P-5 to P-7\n"),
             (r"r'^pid=(\d+) ppid=(\d+) exe=(\S+) cmd=(.*)$'", r"r'^pid=(\d+) ppid=(\d+) comm=(\S+) exe=\S+ cmd=(.*)$'"), ("(pid, 'python3.10')", "(pid, 'python')"), ("open('stage/REH_LINE_SHA.txt')", "open('stage_r2/REH_LINE_SHA.txt')")]:
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)
open('check/check_s02.py', 'x', encoding='utf-8', newline='\n').write(t)
