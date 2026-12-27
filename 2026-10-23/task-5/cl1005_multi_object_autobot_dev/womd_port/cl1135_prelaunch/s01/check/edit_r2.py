import glob


def sub(p, pairs):
    s = open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:70], s.count(a))
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='').write(s)


for p in glob.glob('src_r2/*'):                                          # the folder the scripts live in
    s = open(p, encoding='utf-8', newline='').read()
    open(p, 'w', encoding='utf-8', newline='').write(s.replace('womd/cl1135/s01', 'womd/cl1135/s02').replace('$W/cl1135/s01', '$W/cl1135/s02'))
sub('src_r2/wmo_start_common.sh.in', [
    ('wmo_is_label() {                                       # is this pid the label process of this start?  prints what it is\n  local c x\n',
     "wmo_is_label() {                                       # is this pid the label process of this start?  prints what it is\n  local c x n                                          # the process makes itself non-dumpable: then exe is not readable, comm and cmdline are\n"),
    ('c=${c% }; x=$(readlink "/proc/$1/exe")\n', 'c=${c% }; n=$(cat "/proc/$1/comm"); x=$(readlink "/proc/$1/exe" || echo unreadable)\n'),
    ('| tr -d \' \') exe=$x cmd=$c"\n', '| tr -d \' \') comm=$n exe=$x cmd=$c"\n'),
    ('[ "$c" = "$(wmo_expected)" ] && [[ $(basename "$x") == python* ]]\n', '[ "$c" = "$(wmo_expected)" ] && [[ $n == python* ]]\n'),
])
sub('src_r2/wmo_evidence.py', [
    (r"q = re.search(r'^pid=(\d+) ppid=\d+ exe=(\S+) cmd=(.*)$', p, re.M)", r"q = re.search(r'^pid=(\d+) ppid=\d+ comm=(\S+) exe=\S+ cmd=(.*)$', p, re.M)"),
    ("os.path.basename(q.group(2)).startswith('python')", "q.group(2).startswith('python')"),
])
sub('src_r2/t_evidence.sh', [('echo "pid=$$ ppid=$PPID exe=', 'echo "pid=$$ ppid=$PPID comm=$(cat /proc/$$/comm) exe=')])
s = open('src_r2/chain_s02.sh', encoding='utf-8', newline='').read()
a = s.index('say "== digests of what is deployed"')
b = s.index('say "== P-5, P-7 unit cases"')
s = s[:a] + s[b:]
s = s.replace('# Order: choice of scenes, preflight b r3 (four interpreters), unit cases, release, refusals, rehearsal, evidence cases.\n', '# Second run of the start half (read-back corrected): unit cases, release, refusals, rehearsal, evidence cases.\n')
open('src_r2/chain_s02.sh', 'w', encoding='utf-8', newline='').write(s)
t = open('check/build_s01.py', encoding='utf-8').read()
for x, y in (("D = W + '/cl1135/s01'", "D = W + '/cl1135/s02'"), ("os.makedirs('stage')", "os.makedirs('stage_r2')"), ("rd('src/", "rd('src_r2/"), ("open('stage/'", "open('stage_r2/'"), ("'records/DIFF_%s__%s.txt'", "'records/r2_DIFF_%s__%s.txt'"), ("'select_training_scenes.py', 'preflight_b_r3.py', ", ''), ("'chain_s01.sh'", "'chain_s02.sh'")):
    assert x in t, x
    t = t.replace(x, y)
open('check/build_s02.py', 'x', encoding='utf-8', newline='\n').write(t)
t = open('check/test_shared_log_s01.py', encoding='utf-8').read()
open('check/test_shared_log_s02.py', 'x', encoding='utf-8', newline='\n').write(t.replace("'records/log_s01'", "'records/log_s02'").replace("'stage/", "'stage_r2/"))
t = open('check/check_caller_text.py', encoding='utf-8').read()
open('check/check_caller_text_r2.py', 'x', encoding='utf-8', newline='\n').write(t.replace("'stage/", "'stage_r2/"))
