from pathlib import Path
H = Path(__file__).resolve().parents[1]
p = H / 'derive_kit.py'
s = p.read_text(encoding='utf-8')
a = "        s = s.replace(a, b)\n    put(out / ('tools/diag_full_%s.py' % tag), s)\n"
assert s.count(a) == 1, s.count(a)
s = s.replace(a, """        s = s.replace(a, b)
    s = memory_fix(s)
    put(out / ('tools/diag_full_%s.py' % tag), s)
""")
a = "    put(out / 'tools/run_cause.sh', run)\n"
assert s.count(a) == 1
s = s.replace(a, "    run = careful(run)\n" + a)
a = "def after_production(c, tag, seed, checks, prod, jobs, out, name):\n"
assert s.count(a) == 1
s = s.replace(a, '''def once(s, pairs):
    for a, b in pairs:
        if s.count(a) != 1:
            sys.exit('REFUSED: %d times %r' % (s.count(a), a[:70]))
        s = s.replace(a, b)
    return s


def memory_fix(s):
    """Keep one action's map selection, not a view that holds its whole batch in host memory (seed 07 reached 67 GB, seed 06 was killed, 2026-12-24)."""
    return once(s, [("chosen[t_] = [x[m] for x in sel.layers]", "chosen[t_] = [x[m].clone() for x in sel.layers]")])


def careful(run):
    """Owner, 2026-12-24: a killed part is not run again as it was; a part starts with 80 GiB of host memory available."""
    return once(run, [
        ('  WAITS=0; FAILS=0\\\\n', """  WAITS=0; FAILS=0; HOST=0
  while [ "$(awk '/^MemAvailable:/{print int($2/1048576)}' /proc/meminfo)" -lt 80 ]; do
    [ $HOST -eq 0 ] && echo "$(date -Is) $NAME waits for host memory"
    HOST=$((HOST+1)); [ $HOST -lt 1440 ] || end "STOPPED: $NAME host memory" 1
    sleep $PAUSE
  done
"""),
        ('    RC=$?\\\\n    if [ $RC -eq 4 ]', '    RC=$?\\\\n    [ $RC -eq 137 ] && end "STOPPED: $NAME killed (137), not run again" 1\\\\n    if [ $RC -eq 4 ]')])


''' + a)
p.write_bytes(s.encode())
