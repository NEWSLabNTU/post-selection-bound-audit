r"""Seed-08 copy of s07_prep_tools_r2/test_s07_mtr_end_r2b.py (438c7d4a; module path and the run_cl807_s08 stub changed). PC stub test of the derived seed-08 MTR control module (records/s08_production_prep_r1/cl807_mtr_record_r4.py), supplement 03
section 2 rows M1, M2 and M4. No server, GPU or MTR file is touched.

Stand-ins: a real child process (this file with --sleep) as the MTR process, with a stub GPU listing that lists it while
it lives; the identity check of r1 is replaced by one that reads that process and listing (r1's /proc reading cannot run
on the PC; identity() itself is unchanged r1 code, see the AST check); a timing file appended every 0.3 s, made stale by
stopping the writer and setting its mtime 120 s back; end records written as files. The guard kernels are the registered
ones (the PC copy of gpu_rehearsal_r4.py, digest dcb15f83, loaded by the module's own kernels()), and the share monitor is
the registered GPURehearsal class with __init__/__enter__ replaced (no daemon file) and abort() recording the exit code
75 instead of calling os._exit. Its observed() and monitor() loop (2 s polls) are the registered ones.

Cases:
  T1 M2 pass: process alive, stream fresh, no end record -> baseline captured, share admitted with interval and ratio,
     monitor samples recorded, no abort.
  T2 M2 must-fail: process alive, no end record, stream goes stale during the share -> abort 75 'stream went stale'.
  T3 M1 must-fail (M4 'no end record'): process gone and stream stale, no end record -> share start, parent capture and
     parent resume check all refuse; during a share the same loss -> abort 75.
  T4 M4 'end record appears during a share': record written, then the process killed and the stream made stale ->
     no abort, <receipt>.mtr_end.json with the record's path and SHA-256, the share completes.
  T5 M4 'share starts after the end': record present, process gone, stream stale -> capture gives baseline None with the
     record, the resume check passes, the share is admitted with the record's path and SHA-256 in its MTR receipt and no
     MTR monitor thread.
  T6 M1 must-fail: an end record naming another run_id -> share start and capture refuse.
  T7 an end record that appears during a share naming another run_id -> abort 75.
  T8 an empty end record completed 0.5 s later is read; one left empty refuses after its retries.
usage: python -I -B test_s08_mtr_end_r1.py <scratch_dir>
"""
from contextlib import contextmanager
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import threading
import time
import types

if len(sys.argv) == 2 and sys.argv[1] == '--sleep':
    time.sleep(600)
    sys.exit(0)

T5 = Path(__file__).resolve().parents[3]
MODULE = T5 / 'cl807_wayformer_noise_production/records/s08_production_prep_r1/cl807_mtr_record_r4.py'
GUARD_PC = T5 / 'cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py'
PACKAGE = T5 / 'cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/cl137wf/package'
GPU = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
RUN_ID, ROOT_ID = 'bb2dada56e5546769cbf5c08950e2de9', 'cl829-mtr-nuplan-s20261006-a0002'
scratch = Path(sys.argv[1]).resolve()
scratch.mkdir(parents=True, exist_ok=False)
sys.path.insert(0, str(PACKAGE))
from wfledger.storage import json_new, json_verified  # noqa: E402

spec = importlib.util.spec_from_file_location('gpu_rehearsal_r4', GUARD_PC)
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
spec = importlib.util.spec_from_file_location('cl807_mtr_record_r4_r2', MODULE)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.GUARD = GUARD_PC
STATE = {}


def stub_identity(doc, full=True):
    p = STATE['proc']
    if p.poll() is not None:
        raise ValueError('protected MTR process identity changed')
    if (doc['gpu_uuid'], str(doc['pid'])) not in STATE['apps']():
        raise ValueError('protected MTR process is not on its bound GPU')


m.identity = stub_identity


class Monitor(G.GPURehearsal):
    def __init__(self, receipt):
        self.op, self.output, self.watch, self.receipt = 'formal', receipt.parent, {}, receipt
        self.before = receipt.with_suffix('.before.json')
        self.samples, self.forwards, self.done, self.thread, self.aborted = [], [], threading.Event(), None, None
        self.started, self.timer, self.baseline = G.now(), time.perf_counter(), None

    def abort(self, reason):
        self.aborted = (75, reason)          # stands for os._exit(75)
        self.done.set()


@contextmanager
def guarded(purpose, work):
    mon = Monitor(work / 'records' / (purpose + '.gpu.json'))
    STATE['monitor'] = mon
    try:
        yield mon
    finally:
        mon.done.set()
        if mon.thread:
            mon.thread.join()


class Adapter:
    identity = {'model': 'stub'}


def install_stubs(bindings):
    sys.modules['cl807_gpu_admission'] = types.SimpleNamespace(guarded=guarded)
    sys.modules['model'] = types.SimpleNamespace(production_adapter=lambda b, s, d: (Adapter(), {'checkpoint': {'sha256': 'c' * 64}}))
    sys.modules['run_cl807_s08'] = types.SimpleNamespace(BINDINGS_SHA=sha256(bindings.read_bytes()).hexdigest(), SEED=20261008,
                                                          local_path=lambda rel: bindings)

    def need(ok, message):
        if not ok:
            raise ValueError(message)
    sys.modules['cl807_gates'] = types.SimpleNamespace(need=need)


class Case:
    def __init__(self, name):
        self.dir = scratch / name
        run_dir = self.dir / 'mtr/runs' / RUN_ID
        run_dir.mkdir(parents=True)
        self.timing = run_dir / 'timing_rank0.jsonl'
        self.end = run_dir / 'run_end_record.json'
        with self.timing.open('w', newline='\n') as f:
            for i in range(80):
                f.write(json.dumps(dict(batch_s=0.8, epoch=35, step=i)) + '\n')
        self.proc = subprocess.Popen([sys.executable, '-I', '-B', str(Path(__file__).resolve()), '--sleep'])
        STATE['proc'] = self.proc
        STATE['apps'] = lambda: {(GPU, str(self.proc.pid))} if self.proc.poll() is None else set()
        st = os.stat(self.timing)
        self.doc = dict(pid=self.proc.pid, pid_start_ticks='1', command=['stub'], gpu_uuid=GPU, output=str(self.dir / 'mtr'),
                        run_id=RUN_ID, run_start_identity=dict(root_id=ROOT_ID), timing_path=str(self.timing.resolve()),
                        timing_device=st.st_dev, timing_inode=st.st_ino, ruling_source_sha256='r' * 64)
        self.prod = self.dir / 'production'
        (self.prod / 'records').mkdir(parents=True)
        self.run = types.SimpleNamespace(training_control=self.doc, root=self.prod,
                                         control_identity=dict(protected_training_binding_sha256='b' * 64),
                                         ledger=types.SimpleNamespace(header={'model': Adapter.identity}),
                                         binding={'checkpoint_sha256': 'c' * 64})
        self.writing = threading.Event()
        self.writing.set()
        self.writer = threading.Thread(target=self._write, daemon=True)
        self.writer.start()
        time.sleep(0.4)

    def _write(self):
        step = 80
        while self.writing.is_set():
            with self.timing.open('a', newline='\n') as f:
                f.write(json.dumps(dict(batch_s=0.8, epoch=35, step=step)) + '\n')
            step += 1
            time.sleep(0.3)

    def stale(self):
        self.writing.clear()
        self.writer.join()
        old = time.time() - 120
        os.utime(self.timing, (old, old))

    def kill(self):
        self.proc.kill()
        self.proc.wait()

    def write_end(self, run_id=RUN_ID, text=None):
        data = text if text is not None else json.dumps(dict(schema='cl99-run-end-record-v1', terminal_state='finished', run_id=run_id,
                                                             run_identity=ROOT_ID, completed_epochs=40, target_epochs=40), indent=1)
        with self.end.open('x', newline='\n') as f:
            f.write(data)

    def baseline(self):
        base = m.capture(self.doc)
        json_new(self.prod / 'records/MTR_BASELINE.json', base)
        return base

    def close(self):
        if self.writing.is_set():
            self.writing.clear()
            self.writer.join()
        if self.proc.poll() is None:
            self.kill()


def raises(fn, text):
    try:
        fn()
    except Exception as exc:
        return text in str(exc), f'{type(exc).__name__}: {exc}'
    return False, 'no exception'


def receipt(case, purpose, suffix):
    path = case.prod / 'records' / f'{purpose}.gpu{suffix}'
    return json.loads(path.read_bytes()) if path.is_file() else None


RESULTS = []


def check(name, ok, detail=''):
    RESULTS.append(ok)
    print('PASS' if ok else 'FAIL', name, detail, flush=True)


def main():
    bindings = scratch / 'PRODUCTION_BINDINGS_STUB.json'
    bindings.write_text('{"stub": true}\n')
    install_stubs(bindings)

    c = Case('T1')
    base = c.baseline()
    time.sleep(1.0)  # r2b: rows after the baseline, so the admission interval has a ratio (r1 semantics: no rows -> ratio None)
    with m.gpu_context(c.run, 'share_a') as (adapter, measure):
        time.sleep(4.5)
        mon = STATE['monitor']
    adm = receipt(c, 'share_a', '.mtr_admission.json')
    check('T1 M2 pass: live baseline, admitted with interval and ratio, samples, no abort',
          base['baseline']['rows'] == 60 and 'mtr_end' not in base and adm and adm['ratio'] is not None and 'mtr_end' not in adm
          and len(mon.samples) >= 1 and mon.aborted is None, f'samples={len(mon.samples)} aborted={mon.aborted}')
    c.close()

    c = Case('T2')
    c.baseline()
    with m.gpu_context(c.run, 'share_a'):
        c.stale()
        time.sleep(4.5)
        mon = STATE['monitor']
    check('T2 M2 must-fail: alive, no end record, stale stream -> abort 75', mon.aborted is not None and mon.aborted[0] == 75
          and 'training timing stream went stale' in mon.aborted[1], str(mon.aborted))
    c.close()

    c = Case('T3')
    base = c.baseline()
    c.kill()
    c.stale()
    ok1, d1 = raises(lambda: m.gpu_context(c.run, 'share_b').__enter__(), 'protected MTR process identity changed')
    ok2, d2 = raises(lambda: m.capture(c.doc), 'protected MTR process identity changed')
    ok3, d3 = raises(lambda: m.validate_sample(c.doc, base), 'protected MTR process identity changed')
    check('T3 M1 must-fail: gone + stale + no end record -> share start, capture, resume check refuse', ok1 and ok2 and ok3, f'{d1} | {d2} | {d3}')
    c.close()
    c = Case('T3b')
    c.baseline()
    with m.gpu_context(c.run, 'share_a'):
        c.kill()
        c.stale()
        time.sleep(4.5)
        mon = STATE['monitor']
    check('T3b M1 must-fail in flight: gone + stale + no end record -> abort 75', mon.aborted is not None and mon.aborted[0] == 75
          and 'identity changed' in mon.aborted[1], str(mon.aborted))
    c.close()

    c = Case('T4')
    c.baseline()
    done = False
    with m.gpu_context(c.run, 'share_a') as (adapter, measure):
        time.sleep(2.5)
        c.write_end()
        c.kill()
        c.stale()
        time.sleep(4.5)
        mon = STATE['monitor']
        done = True
    end = receipt(c, 'share_a', '.mtr_end.json')
    want = sha256(c.end.read_bytes()).hexdigest()
    check('T4 M4 end record during a share: no abort, mtr_end receipt with path and SHA-256, share completes',
          done and mon.aborted is None and end and end['mtr_end']['sha256'] == want and end['mtr_end']['path'] == str(c.end),
          f'aborted={mon.aborted} end={end and end["mtr_end"]}')
    c.close()

    c = Case('T5')
    c.baseline()
    c.write_end()
    c.kill()
    c.stale()
    cap = m.capture(c.doc)
    fixed = json.loads((c.prod / 'records/MTR_BASELINE.json').read_bytes())
    sample, ratio, exceeded = m.validate_sample(c.doc, fixed)
    with m.gpu_context(c.run, 'share_c') as (adapter, measure):
        time.sleep(2.5)
        mon = STATE['monitor']
    adm = receipt(c, 'share_c', '.mtr_admission.json')
    want = sha256(c.end.read_bytes()).hexdigest()
    check('T5 M4 share after the end: capture end form, resume check passes, admitted with record path and SHA-256, no MTR thread',
          cap['baseline'] is None and cap['mtr_end']['sha256'] == want and sample['mtr_end']['sha256'] == want and ratio is None
          and exceeded is False and adm and adm['mtr_end']['sha256'] == want and adm['mtr_end']['path'] == str(c.end)
          and mon.thread is None and mon.aborted is None, f'thread={mon.thread} adm={adm and adm.get("mtr_end")}')
    c.close()

    c = Case('T6')
    c.baseline()
    c.write_end(run_id='0' * 32)
    c.kill()
    c.stale()
    ok1, d1 = raises(lambda: m.gpu_context(c.run, 'share_b').__enter__(), 'MTR end record does not name the bound run')
    ok2, d2 = raises(lambda: m.capture(c.doc), 'MTR end record does not name the bound run')
    check('T6 M1 must-fail: end record naming another run_id -> share start and capture refuse', ok1 and ok2, f'{d1} | {d2}')
    c.close()

    c = Case('T7')
    c.baseline()
    with m.gpu_context(c.run, 'share_a'):
        time.sleep(2.5)
        c.write_end(run_id='0' * 32)
        time.sleep(3)
        mon = STATE['monitor']
    check('T7 end record naming another run appears in flight -> abort 75', mon.aborted is not None and mon.aborted[0] == 75
          and 'does not name the bound run' in mon.aborted[1], str(mon.aborted))
    c.close()

    c = Case('T8')
    c.write_end(text='')
    full = json.dumps(dict(schema='cl99-run-end-record-v1', terminal_state='finished', run_id=RUN_ID, run_identity=ROOT_ID), indent=1)

    def complete():
        time.sleep(0.5)
        with c.end.open('w', newline='\n') as f:
            f.write(full)
    t = threading.Thread(target=complete)
    t.start()
    got = m.ended(c.doc)
    t.join()
    c2 = Case('T8b')
    c2.write_end(text='')
    ok, d = raises(lambda: m.ended(c2.doc), 'MTR end record is not readable JSON')
    check('T8 empty end record completed 0.5 s later is read; one left empty refuses', got is not None and got['terminal_state'] == 'finished' and ok, d)
    c.close()
    c2.close()

    print('SUMMARY %d/%d' % (sum(RESULTS), len(RESULTS)))
    return 0 if all(RESULTS) else 1


if __name__ == '__main__':
    sys.exit(main())
