"""Own draft, after the rehearsal and before any real run: other users of 118 moved the free space of / by 23.6 GB within 20 minutes, so low space now holds a shard back (read again every minute, 12 hours at most) instead of stopping the job.
The line is 30 GB: 23.6 GB of swing seen plus four shards being written (3.9 GB), rounded up."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]
def sub(f, pairs):
    p = H / f; t = p.read_text(encoding='utf-8')
    for a, b in pairs: assert t.count(a) == 1, (f, t.count(a), a[:70]); t = t.replace(a, b)
    p.write_bytes(t.encode())
sub('code/main_job.sh', [('LINE=34000000000', 'LINE=30000000000'), ('/ keeps 34 GB before every shard.', 'A shard starts only with 30 GB free on /; with less it waits.'),
    ('''      [ "$(free_bytes)" -ge "$LINE" ] || { log "LOW_SPACE $(free_bytes) before $tag"; echo "low space before $tag" > "$S/STOPPED"; return 8; }\n''', '''      take_space "$tag"; rc=$?; [ "$rc" = 0 ] || { log "SPACE rc=$rc before $tag"; return "$rc"; }\n'''),
    ('worker() {  # card number', '''take_space() {  # shard: until / has the line; 0 enough, 8 short for 12 h, 9 halted
  local i=0; until [ "$(free_bytes)" -ge "$LINE" ]; do halted "low space before $1" && return 9; [ $((i % 30)) = 0 ] && log "LOW_SPACE $(free_bytes) before $1"; i=$((i + 1)); [ "$i" -ge 720 ] && return 8; sleep 60; done
}
worker() {  # card number''')])
sub('tools/test_main_job.py', [("""C = make('low', df=33999999999); rc, o = go(C); case('18_low_space', (['card_gpu0', 'card_gpu1', 'dry'], 'JOB_END lanes rc 8 8 shards done 0 of 36 total rc=not_run'), (sorted(tag(x) for x in ent(C)), end(o)))""",
 """C = make('low', df=29999999999, done=ALL[:33]); seen = []
    def more(c):
        until(lambda d: len(ent(d)) == 3, stop=False)(c); time.sleep(8); seen.append(len(ent(c))); (c / 'df').write_bytes(b'30000000000\\n')
    rc, o = go(C, during=more); case('18_low_space_waits_then_goes_on', (3, True, 'JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0'), (seen[0], ' LOW_SPACE 29999999999 before 20261008_s09' in o, end(o)))
    C = make('low_yield', df=29999999999); rc, o = go(C, during=until(lambda c: len(ent(c)) == 3)); case('18b_yield_while_space_is_short', 'JOB_END lanes rc 9 9 shards done 0 of 36 total rc=not_run', end(o))"""),
 ("def until(f):  # the condition, then the YIELD file", "def until(f, stop=True):  # the condition, then the YIELD file"), ("        time.sleep(1); (C / 'J/YIELD').write_bytes(b'')", "        if stop: time.sleep(1); (C / 'J/YIELD').write_bytes(b'')")])
