"""Changes asked for by CL1192 section 3 and CL1193 section 2 items 3, 4: cards are taken by free memory, each lane logs its own end at once, out of card memory is waited out, and a shard that can reach neither the lab drive nor / stays in memory and says so. Before the first run on a card; replacements must hit once."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]
def edit(f, pairs):
    p = H / f; t = p.read_text(encoding='utf-8')
    for x, y in pairs: assert t.count(x) == 1, (f, t.count(x), x[:80]); t = t.replace(x, y)
    p.write_bytes(t.encode()); print('ok', f)
edit('code/subset_job.sh', [
 ('A card is taken when no process of anyone else is on it.', 'A shard starts on a card that has 4,000 MiB free, whoever else is on it; each card is judged for itself.'),
 ('LINE=30000000000; RAM=16000000; LIMIT=21600', 'LINE=30000000000; RAM=16000000; LIMIT=21600; NEED=4000'),
 ('foreign() {  # processes on the card that are not of this job; a failed query counts as one', 'card_free() { local m; m=$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits 2>/dev/null | head -1 | tr -d " \\r"); case "$m" in ""|*[!0-9]*) echo 0 ;; *) echo "$m" ;; esac; }  # MiB; a failed query counts as 0\nforeign() {  # for the log: processes on the card that are not of this job'),
 ('take_card() {  # card: until nobody else is on it; 0 free, 10 busy for 12 h, 9 halted', 'take_card() {  # card: until it has NEED MiB free; 0 free, 10 full for 12 h, 9 halted'),
 ('until [ -z "$(foreign "$1")" ]; do', 'until [ "$(card_free "$1")" -ge "$NEED" ]; do'),
 ('log "WAIT_CARD $1 others [', 'log "WAIT_CARD $1 free $(card_free "$1") MiB others ['),
 ('local g=$1 n=$2 seed k tag a rc', 'local g=$1 n=$2 seed k tag a f m rc'),
 ('    for a in 1 2; do\n', '    a=0; f=0; m=0; while :; do a=$((a + 1))\n'),
 ('      [ "$rc" = 100 ] && [ "$a" = 1 ] && { log "RETRY $tag"; continue; }\n', '      [ "$rc" = 101 ] && [ "$m" -lt 10 ] && { m=$((m + 1)); log "OUT_OF_CARD_MEMORY $tag time $m free $(card_free "$g") MiB"; sleep 60; continue; }\n      [ "$rc" = 100 ] && [ "$f" = 0 ] && { f=1; log "RETRY $tag"; continue; }\n'),
 ('lane gpu0 "$GPU0" & p0=$!; lane gpu1 "$GPU1" & p1=$!; wait "$p0"; r0=$?; log "LANE_END gpu0 rc=$r0"; wait "$p1"; r1=$?; log "LANE_END gpu1 rc=$r1"', '( lane gpu0 "$GPU0"; r=$?; log "LANE_END gpu0 rc=$r"; exit "$r" ) & p0=$!; ( lane gpu1 "$GPU1"; r=$?; log "LANE_END gpu1 rc=$r"; exit "$r" ) & p1=$!; wait "$p0"; r0=$?; wait "$p1"; r1=$?')])
edit('code/run_shard.py', [
 ("the memory copy goes to the run folder if / keeps 30 GB after it; the job stops.", "the memory copy goes to the run folder if / keeps 30 GB after it; the job stops. While / has no room for it the process stays, says HOLDING and leaves a file HOLDING in the run folder; it goes on when / has room or, after a timeout, when the lab drive takes the file."),
 ('Exit 0 checked and stored; 100 the entry failed (may be tried once more);', 'Exit 0 checked and stored; 100 the entry failed (may be tried once more); 101 the card had no memory left (wait and try again);'),
 ('LINE = 30_000_000_000', 'LINE, PAUSE = 30_000_000_000, 60'),
 ("    except BaseException: traceback.print_exc(); return 1\n", "    except BaseException as s: traceback.print_exc(); return 101 if type(s).__name__ == 'OutOfMemoryError' else 1\n"),
 ('    """Memory copies that did not reach the lab drive go to the run folder, if / keeps the line."""\n    out = []\n', '    """Memory copies that did not reach the lab drive go to the run folder, if / keeps the line. Returns {arm: file}."""\n    out = {}\n'),
 ("out.append(str(p)); say('RESCUED', p, n)\n    return out\n", """out[a] = str(p); say('RESCUED', p, n)
    return out
def hold(x, keep, stored, code):
    \"\"\"After a failed store: to the local disk, or, after a timeout, to the lab drive after all; nothing leaves the memory before one of the two has it. Returns (exit code, {arm: local file}).\"\"\"
    out, flag, told = {}, Path(x['run']) / 'HOLDING', 0
    while True:
        out |= rescue(x, {a: keep[a] for a in check_pos.ARMS if a not in stored and a not in out}); left = [a for a in check_pos.ARMS if a not in stored and a not in out]
        if not left: return (0 if not out else code), out
        if time.time() - told > 600: told = time.time(); flag.write_text(f'{time.strftime("%Y-%m-%dT%H:%M:%S%z")} in memory only: {left}\\n'); say('HOLDING', left, 'in memory: no room on / and not on the lab drive')
        time.sleep(PAUSE)
        for a in left if code == 8 else []:
            try: stored[a] = nas_store.store(keep[a], f"{x['final']}_{a}.sqlite", say=say, limit=0)
            except nas_store.Unequal: traceback.print_exc(); code = 6; break
            except TimeoutError: break
"""),
 ("    if rc: return 100\n", "    if rc: return 101 if rc == 101 else 100\n"),
 ("    gc.collect(); import torch; x['device'] != 'cpu' and torch.cuda.empty_cache()\n", "    gc.collect(); import torch; peak = torch.cuda.max_memory_reserved() if x['device'] != 'cpu' else 0; x['device'] != 'cpu' and torch.cuda.empty_cache()\n"),
 ("        if code: res['rescued'] = rescue(x, {a: keep[a] for a in check_pos.ARMS if a not in stored})\n", "        if code: code, res['rescued'] = hold(x, keep, stored, code)\n"),
 ('res.update(stored=stored, exit=code, seconds=', 'res.update(stored=stored, exit=code, card_bytes_reserved_at_most=peak, seconds=')])
