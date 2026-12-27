"""Rewrites the parts of the draft noise_share.py (never run, sent or digested) that changed in design: a pool of writer threads,
shards on the NAS, the running ledger on the local disk and its final copy on the NAS."""
p = "noise_share.py"
t = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:80])
    t = t.replace(a, b)
a, z = t.index('"""CL1020-34'), t.index('import io\n')
t = t[:a] + '''"""CL1020-34 section B: one segment computed on 133 and written straight to the NAS. Sets: the curve amplitudes (N1, N1b at 0.3,
1.0, 3.0 m) and N2 at 0.01 m. Same inputs, checks, model, batches, shard bytes and ledger lines as noise_curve.py (589912ff) and
noise_reg.py (4c395815), whose functions are used here unchanged. Only the writing differs: THREADS threads write the shards to
SEG_DIR (temporary file, fsync, rename) while the next window is computed, so the card does not wait for the NAS.
Usage (from the runtime directory; PYTHONPATH and process env as the driver sets them):
  runtime/bin/python -Bu tools/noise_share.py RUNTIME SEG_DIR LEDGER_DIR SEED SET AMP_M LO HI STOP_FILE [synthetic]
  SET 1, 2, 3 = amplitude index of 0.3, 1.0, 3.0 m (N1, N1b); SET n2_0p01m = N2 at index 0, 0.01 m
The running ledger is in LEDGER_DIR on the local disk, lines in window order, each only after its shard was renamed into place; a
resumed run re-hashes the shards it lists. When the range is complete the ledger is written to SEG_DIR in one piece. At most
WAITING windows are held in memory; if the NAS is slower than the card the loop waits: write_wait_s in NOISE_END.
No labels, no scoring. Exit 0 done or stopped at a boundary, 3 refused, 5 a file could not be written or read (resumable).
"""
''' + t[z:]
sub("import time\nfrom pathlib import Path", "import time\nfrom concurrent.futures import ThreadPoolExecutor\nfrom pathlib import Path")
sub("WAITING = 16\n", "WAITING, THREADS = 16, 6\n")
a, z = t.index("class Writer("), t.index("def main():")
t = t[:a] + '''class Writer:
    """put() hands one window over; shards are written by the pool, ledger lines by one thread in the order of put()."""

    def __init__(self, ledgers):
        self.ledgers, self.pool, self.q = Path(ledgers), ThreadPoolExecutor(THREADS), queue.Queue(WAITING)
        self.error, self.wait_s, self.drain_s, self.shard_s = None, 0.0, 0.0, []
        self.thread = threading.Thread(target=self._commit, daemon=True)
        self.thread.start()

    def _shard(self, path, data):
        t = time.monotonic()
        sha = b.atomic_write_bytes(path, data)
        self.shard_s.append(time.monotonic() - t)
        return sha

    def _commit(self):
        while True:
            job = self.q.get()
            if job is None:
                return
            if self.error is not None:
                continue
            try:
                lines = [(kind, dict(line, sha256=fut.result())) for kind, fut, line in job]
                for kind, line in lines:
                    with open(self.ledgers / kind / "LEDGER.jsonl", "a", encoding="utf-8") as f:
                        f.write(b.canonical_json(line) + "\\n")
                        f.flush()
                        os.fsync(f.fileno())
            except BaseException as exc:
                self.error = exc

    def check(self):
        if self.error is not None:
            raise WriteFailed(repr(self.error))

    def put(self, seg, job):
        self.check()
        t = time.monotonic()
        self.q.put([(kind, self.pool.submit(self._shard, str(seg / kind / line["file"]), data), line) for kind, data, line in job])
        self.wait_s += time.monotonic() - t

    def close(self):
        t = time.monotonic()
        self.q.put(None)
        self.thread.join()
        self.pool.shutdown()
        self.drain_s = time.monotonic() - t
        self.check()


class WriteFailed(Exception):
    pass


def load_done(seg, ledgers, kinds):
    """Windows with a ledger line whose shard on the NAS has that digest; a shard that differs is refused."""
    rows = [(kind, json.loads(x)) for kind in kinds if (ledgers / kind / "LEDGER.jsonl").is_file()
            for x in (ledgers / kind / "LEDGER.jsonl").read_text().splitlines()]
    with ThreadPoolExecutor(THREADS) as pool:
        got = list(pool.map(lambda q: b.sha256_file(str(seg / q[0] / q[1]["file"])), rows))
    done = {}
    for (kind, line), sha in zip(rows, got):
        if sha != line["sha256"]:
            raise b.Refused("existing %s shard differs from its ledger line: %s" % (kind, line["file"]))
        done.setdefault(line["window_id"], set()).add(kind)
    return done


''' + t[z:]
sub('''    runtime, seg, seed, name, amp_text = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
    lo, hi, stop_file = int(sys.argv[6]), int(sys.argv[7]), Path(sys.argv[8])
    mode = sys.argv[9] if len(sys.argv) > 9 else "real"
''', '''    runtime, seg, ledgers, seed, name, amp_text = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
    lo, hi, stop_file = int(sys.argv[7]), int(sys.argv[8]), Path(sys.argv[9])
    mode = sys.argv[10] if len(sys.argv) > 10 else "real"
''')
sub('''    else:
        seg.mkdir(parents=False)
        for kind in kinds:
            (seg / kind / "w").mkdir(parents=True)
    done = r.load_done(seg, kinds)
''', '''    for kind in kinds:
        if not resumed and (ledgers / kind).exists():
            raise b.Refused("a local ledger exists but the segment folder does not: %s" % (ledgers / kind))
        (ledgers / kind).mkdir(parents=True, exist_ok=True)
        (seg / kind / "w").mkdir(parents=True, exist_ok=True)
    done = load_done(seg, ledgers, kinds)
''')
sub('output="NAS, written by a thread"', 'output="%s, %d writer threads, running ledger in %s" % (seg, THREADS, ledgers)')
sub('reason, t_loop, writer = "range done", time.monotonic(), Writer()\n    writer.start()\n', 'reason, t_loop, writer = "range done", time.monotonic(), Writer(ledgers)\n')
sub('''            job.append((seg / kind, rel, data, {"window_id"''', '''            job.append((kind, data, {"window_id"''')
sub("            writer.put(job)\n", "            writer.put(seg, job)\n")
sub("| {j[0].name for j in job}", "| {j[0] for j in job}")
sub('''    n_done = sum(1 for i in first if complete(i))
''', '''    n_done = sum(1 for i in first if complete(i))
    if n_done == len(first):
        for kind in kinds:
            text = (ledgers / kind / "LEDGER.jsonl").read_bytes() if (ledgers / kind / "LEDGER.jsonl").is_file() else b""
            b.atomic_write_bytes(str(seg / kind / "LEDGER.jsonl"), text)
    shard_s = sorted(writer.shard_s) or [0.0]
''')
sub("write_s=writer.write_s, write_wait_s=writer.wait_s,", "write_wait_s=writer.wait_s, write_drain_s=writer.drain_s,\n                   shard_write_p50_s=shard_s[len(shard_s) // 2], shard_write_max_s=shard_s[-1],")
sub('''        sys.exit(3)
''', '''        sys.exit(3)
    except (WriteFailed, OSError) as exc:
        print("NOISE_FILE_ERROR", repr(exc), flush=True)
        sys.exit(5)
''')
open(p, "w", encoding="utf-8", newline="\n").write(t)
