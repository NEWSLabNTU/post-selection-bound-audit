#!/usr/bin/env python3
"""CL106r1: the 8 job tests.  Synthetic roots (test_repack.Fixture), the real repack_h5 and verify_repack (as a subprocess), and a
stand-in ledger: the real LedgerScheduler of cross_stage_ledger.py 81af7620 on a temporary SQLite file, called in process.  The
stand-in client can lose a reply after the scheduler acted ('lost') or before it acted ('dropped'), both as socket.timeout.
The rev10 loader pass of the pilot needs torch and the server roots; it is replaced by a stub here (eviction and mincore run)."""
import hashlib
import importlib.util
import json
import os
import socket
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import h5py
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CL104 = os.path.dirname(HERE)
sys.path[:0] = [CL104, HERE]
import job_repack  # noqa: E402
from test_repack import Fixture  # noqa: E402

LEDGER = os.path.join(CL104, '..', '..', 'task-4', 'task_C_v1_2', 'code', 'cross_stage_ledger.py')
LEDGER_SHA = '81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f'
SPEC3 = (('train-s02-batch-9001-autobot-full', 7), ('train-s02-batch-9002-autobot-full', 5), ('train-s02-batch-9003-autobot-full', 6))
PILOT = SPEC3[0][0]
MIB = 1 << 20


def load_ledger():
    with open(LEDGER, 'rb') as fh:
        if hashlib.sha256(fh.read()).hexdigest() != LEDGER_SHA:
            raise RuntimeError('stand-in ledger is not 81af7620')
    spec = importlib.util.spec_from_file_location('cross_stage_ledger_81af7620', LEDGER)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses look the module up while it executes
    spec.loader.exec_module(module)
    return module


CSL = load_ledger()


def job_rows(job):
    with open(os.path.join(job.jd, 'rows.jsonl'), 'rb') as fh:
        return [json.loads(line) for line in fh.read().decode('utf-8').splitlines()]


class StandIn:
    """Client interface of ledger_client.py over the real scheduler; lost/dropped replies raise socket.timeout."""

    def __init__(self, scheduler, lost=(), dropped=()):
        self.s, self.lost, self.dropped, self.calls = scheduler, set(lost), set(dropped), []

    def _call(self, op, **kw):
        self.calls.append(op)
        if op in self.dropped:
            raise socket.timeout('timed out (request never reached the ledger)')
        result = getattr(self.s, op)(**kw)
        if op in self.lost:
            raise socket.timeout('timed out (the ledger acted, the reply was lost)')
        return result

    def reserve(self, **kw):
        return self._call('reserve', **kw)

    def authorize_write(self, **kw):
        return self._call('authorize_write', **kw)

    def commit(self, **kw):
        return self._call('commit', **kw)

    def hold(self, **kw):
        return self._call('hold', **kw)

    def status(self):
        return self._call('status')


def drop_cache(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
        os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED)
    finally:
        os.close(fd)


class StubPilot(job_repack.Job):
    """Real eviction and mincore (the file is dropped from the page cache first, as the 90 GiB read does on the server);
    the rev10 loader pass only records what it was asked to read and reports all of it read, in order."""
    short_by = 0

    def loader_pass(self, rid, override, h5_path, keys, just_before):
        drop_cache(h5_path)
        at_start = just_before()
        return {'stub': True, 'h5_path': h5_path, 'override': override, 'samples': len(keys) - self.short_by,
                'in_request_order': True, 'resident_at_start': at_start}


class Env:
    def __init__(self, base, free=7 * 10 ** 12, spec=SPEC3):
        self.base = base
        self.fx = Fixture(base, spec=spec)
        self.wd = os.path.join(base, 'wd')
        config = CSL.LedgerConfig(Path(base), Path(base) / 'ledger.sqlite3', 4 * 10 ** 12,
                                  {'autobot_h5': CSL.Budget('autobot_h5', 1_100_000_000_000, 4 * 1024 ** 3)}, (),
                                  {'kind': 'unix', 'path': os.path.join(base, 'sock')}, 4096, 65536)
        self.scheduler = CSL.LedgerScheduler(config, disk_free=lambda p: free, sleeper=lambda s: None)
        self.jobs = 0

    def cfg(self, phase, **over):
        self.jobs += 1
        jd = os.path.join(self.base, 'job_%02d' % self.jobs)
        os.mkdir(jd)
        cfg = {'phase': phase, 'lock_tag': '%s_job%02d' % (phase, self.jobs), 'roots_table': self.fx.table, 'roots_table_sha256': self.fx.table_sha, 'manifest': self.fx.manifest,
               'manifest_sha256': self.fx.manifest_sha, 'out_base': self.fx.out, 'write_domain': self.wd, 'job_dir': jd,
               'deploy_dir': CL104, 'python': sys.executable, 'verify_script': os.path.join(CL104, 'verify_repack.py'),
               'nvidia_smi': [sys.executable, '-c', 'pass'], 'pilot_root': PILOT, 'attempt': 'a01', 'deadline_s': 129600, 'settle_s': 0,
               # The fixture roots are ~100 KB, so 2% cannot hold CL104r2's C (64 MiB + P + 8 KiB) as it does on real roots
               # (2% >= 216 MB there, REPORT_CL106r1.md section 3).  128 MiB more in fixed_bytes puts the test limit in the same
               # regime; R - limit stays 256 MiB as in production.
               'margin': {'percent': 2, 'fixed_bytes': 384 * MIB, 'limit_headroom_bytes': 256 * MIB},
               'ledger': {'stage': 'autobot_h5', 'component': 'h5_trainorder_repack', 'task_prefix': 'autobot_h5:trainorder-',
                          'floor_bytes': 4 * 10 ** 12},
               'pilot': {'evict_bytes': 1, 'samples': 4, 'workers': 2, 'batch': 128, 'resident_limit': 0.10}}
        cfg.update(over)
        return cfg

    def run(self, job_cls, phase, client, over=None, **kw):
        job = job_cls(self.cfg(phase, **(over or {})), client=client, **kw)
        code = job.run()
        with open(os.path.join(job.jd, 'terminal.json'), 'rb') as fh:
            return code, json.loads(fh.read().decode('utf-8')), job

    def rows(self, prefix='autobot_h5:trainorder-'):
        return [r for r in self.scheduler.status()['reservations'] if r['task_id'].startswith(prefix)]

    def out(self, rid):
        return os.path.join(self.fx.out, rid)

    def done(self, rid):
        return os.path.exists(os.path.join(self.wd, 'done', rid + '.json'))


class JobTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = os.path.realpath(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_1_budget_short_no_reserve_no_write(self):
        env = Env(self.base, free=4 * 10 ** 12 + 10 * MIB)  # free - inflight - R < 4 TB
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(StubPilot, 'pilot', client)
        self.assertEqual(term['state'], 'stopped_budget_gate')
        self.assertFalse(term['detail']['gate']['ok'])
        self.assertNotIn('reserve', client.calls)
        self.assertEqual(env.rows(), [])
        self.assertEqual(os.listdir(env.fx.out), [])

    def test_2_pilot_normal(self):
        env = Env(self.base)
        client = StandIn(env.scheduler)
        _code, term, job = env.run(StubPilot, 'pilot', client)
        self.assertEqual(term['state'], 'pilot_completed', term)
        self.assertEqual(client.calls.count('reserve'), 1)
        self.assertEqual(client.calls.count('commit'), 1)
        self.assertNotIn('hold', client.calls)
        rows = env.rows()
        self.assertEqual([(r['task_id'], r['state'], r['component']) for r in rows],
                         [('autobot_h5:trainorder-%s-a01' % PILOT, 'COMMITTED', 'h5_trainorder_repack')])
        self.assertEqual(rows[0]['output_root'], env.out(PILOT))
        self.assertTrue(env.done(PILOT))
        with open(os.path.join(env.wd, 'verify', PILOT + '.jsonl'), 'rb') as fh:
            self.assertTrue(json.loads(fh.read().decode('utf-8').splitlines()[-1])['passed'])
        with open(os.path.join(env.wd, 'pilot', 'throughput.json'), 'rb') as fh:
            tp = json.loads(fh.read().decode('utf-8'))
        self.assertEqual(tp['pass_new']['h5_path'], os.path.join(env.out(PILOT), '0.h5'))
        self.assertEqual(tp['pass_new']['override']['train_data_path'], 'data/%s/h5_trainorder' % PILOT)
        self.assertTrue(tp['pass_old']['h5_path'].endswith(os.path.join('orig', PILOT, '0.h5')))
        self.assertIn('fraction', tp['resident_before_new']['new'])
        ci = tp['close_increment']  # u_after_close - u_before_close; file_list reported apart
        self.assertEqual(ci['close_increment_bytes'], ci['u_after_close'] - ci['u_before_close'])
        self.assertEqual(ci['file_list']['allocated_bytes'],
                         os.lstat(os.path.join(env.out(PILOT), 'file_list.pkl')).st_blocks * 512)
        self.assertGreater(ci['file_list']['size_bytes'], 0)
        self.assertEqual(sorted(os.listdir(env.fx.out)), [PILOT])  # only the pilot root
        end = next(r for r in job_rows(job) if r['kind'] == 'root_end')
        self.assertEqual(end['reservation_bytes'] - end['limit_bytes'], 256 * MIB)
        self.assertEqual(end['actual_bytes'], rows[0]['actual_written_bytes'])
        rep = end['repack']  # CL104r2: checked before every write, never above the limit
        self.assertEqual(rep['limit_bytes'], end['limit_bytes'])
        self.assertGreater(rep['gate_checks'], 7)
        self.assertLessEqual(rep['max_check_bytes'], end['limit_bytes'])
        self.assertLessEqual(rep['final_used_bytes'], end['limit_bytes'])
        with open(os.path.join(env.wd, 'done', PILOT + '.json'), 'rb') as fh:
            done = json.loads(fh.read().decode('utf-8'))
        self.assertTrue(done['order_only_same_inputs']['passed'])  # --root counts only with --order-only on the same inputs
        self.assertEqual((done['order_only_same_inputs']['roots_table_sha256'], done['order_only_same_inputs']['manifest_sha256']),
                         (env.fx.table_sha, env.fx.manifest_sha))

    def test_3_overrun_stop_held_or_unbillable(self):
        class Overrun(StubPilot):
            def limit(self, reservation):
                return 1  # OverrunStop at the first check of repack_h5

        env = Env(self.base)
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(Overrun, 'pilot', client)
        self.assertEqual(term['state'], 'held', term)
        d = term['detail']
        self.assertTrue(d['overrun_stop'])
        self.assertIn('limit', d['error'])  # raised against the limit before the write that would cross it (CL104r2/r3)
        self.assertLessEqual(d['actual_bytes'], d['reservation_bytes'])
        self.assertEqual(h5py.h5f.get_obj_count(h5py.h5f.OBJ_ALL, h5py.h5f.OBJ_FILE), 0)
        row = env.rows()[0]
        self.assertEqual((row['state'], row['actual_written_bytes']), ('HELD', d['actual_bytes']))
        self.assertTrue(os.path.isdir(env.out(PILOT)))  # kept as written, or made empty when nothing was created (r2 B2)
        self.assertNotIn('commit', client.calls)

        class Unbillable(StubPilot):
            def reservation(self, orig):
                return 4096  # what is written is larger than this

            def limit(self, reservation):
                return 1 << 30  # repack_h5 writes the whole root; the job's measurement then finds actual > R

        base2 = os.path.join(self.base, 'second')
        os.mkdir(base2)
        env2 = Env(base2)
        client2 = StandIn(env2.scheduler)
        _code, term2, _job = env2.run(Unbillable, 'pilot', client2)
        self.assertEqual(term2['state'], 'stopped_overrun_unbillable', term2)
        self.assertGreater(term2['detail']['actual_bytes'], 4096)
        self.assertNotIn('hold', client2.calls)
        self.assertEqual([(r['state'], r['reserved_bytes']) for r in env2.rows()], [('ACTIVE', 4096)])
        self.assertTrue(os.path.isdir(env2.out(PILOT)))

    def test_4_reserve_reply_lost(self):
        env = Env(self.base)
        client = StandIn(env.scheduler, lost={'reserve'})
        _code, term, job = env.run(StubPilot, 'pilot', client)
        self.assertEqual(term['state'], 'pilot_completed', term)
        self.assertEqual(client.calls.count('reserve'), 1)  # not repeated
        self.assertEqual([r['state'] for r in env.rows()], ['COMMITTED'])
        self.assertIn('reserve_reconciled', [r['kind'] for r in job_rows(job)])

        base2 = os.path.join(self.base, 'second')
        os.mkdir(base2)
        env2 = Env(base2)
        client2 = StandIn(env2.scheduler, dropped={'reserve'})
        _code, term2, _job = env2.run(StubPilot, 'pilot', client2)
        self.assertEqual(term2['state'], 'stopped_reserve_unconfirmed', term2)
        self.assertEqual(client2.calls.count('reserve'), 1)
        self.assertEqual(env2.rows(), [])
        self.assertEqual(os.listdir(env2.fx.out), [])

    def test_5_commit_reply_lost(self):
        env = Env(self.base)
        client = StandIn(env.scheduler, lost={'commit'})
        _code, term, _job = env.run(StubPilot, 'pilot', client)
        self.assertEqual(term['state'], 'pilot_completed', term)
        self.assertNotIn('hold', client.calls)
        self.assertEqual([r['state'] for r in env.rows()], ['COMMITTED'])
        self.assertTrue(env.done(PILOT))

        base2 = os.path.join(self.base, 'second')
        os.mkdir(base2)
        env2 = Env(base2)
        client2 = StandIn(env2.scheduler, dropped={'commit'})
        _code, term2, _job = env2.run(StubPilot, 'pilot', client2)
        self.assertEqual(term2['state'], 'stopped_commit_unconfirmed', term2)
        self.assertNotIn('hold', client2.calls)
        self.assertEqual([r['state'] for r in env2.rows()], ['ACTIVE'])
        self.assertTrue(os.path.isfile(os.path.join(env2.out(PILOT), '0.h5')))

    def test_6_verify_fails_new_file_kept(self):
        class Tampered(StubPilot):
            def repack(self, rid, limit):
                row = super().repack(rid, limit)
                with h5py.File(os.path.join(self.cfg['out_base'], rid, '0.h5'), 'r+') as f:
                    key = sorted(f.keys())[0]
                    data = f[key]['obj_trajs'][()]
                    f[key]['obj_trajs'][...] = data + np.float32(1)
                return row

        env = Env(self.base)
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(Tampered, 'pilot', client)
        self.assertEqual(term['state'], 'verify_failed', term)
        self.assertTrue(os.path.isfile(os.path.join(env.out(PILOT), '0.h5')))
        self.assertEqual([r['state'] for r in env.rows()], ['COMMITTED'])
        self.assertFalse(env.done(PILOT))

    def test_7_deadline_during_a_root(self):
        env = Env(self.base)
        clock = {'now': 0.0}

        class Late(job_repack.Job):
            def one_root(self, r):
                super().one_root(r)
                clock['now'] += 100.0  # the deadline passes while this root is being processed (after its reservation)

        client = StandIn(env.scheduler)
        _code, term, _job = env.run(Late, 'rest', client, over={'deadline_s': 50}, clock=lambda: clock['now'])
        first, second = SPEC3[1][0], SPEC3[2][0]
        self.assertEqual(term['state'], 'deadline_after_' + first, term)
        self.assertTrue(env.done(first))
        self.assertFalse(os.path.exists(env.out(second)))
        self.assertEqual([(r['task_id'], r['state']) for r in env.rows()], [('autobot_h5:trainorder-%s-a01' % first, 'COMMITTED')])

    def test_8_restart_skips_recorded_and_stops_on_unrecorded(self):
        env = Env(self.base)
        clock = {'now': 0.0}

        class Late(job_repack.Job):
            def one_root(self, r):
                super().one_root(r)
                clock['now'] += 100.0

        _code, term0, _job = env.run(Late, 'rest', StandIn(env.scheduler), over={'deadline_s': 50}, clock=lambda: clock['now'])
        self.assertEqual(term0['state'], 'deadline_after_' + SPEC3[1][0])
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(job_repack.Job, 'rest', client)
        self.assertEqual(term['state'], 'completed_verified', term)
        self.assertEqual(client.calls.count('reserve'), 1)  # only the root not yet done
        self.assertEqual(sorted(r['state'] for r in env.rows()), ['COMMITTED', 'COMMITTED'])
        os.mkdir(env.out(PILOT))  # a root directory this job never recorded
        client3 = StandIn(env.scheduler)
        _code, term3, _job = env.run(job_repack.Job, 'rest', client3)
        self.assertEqual(term3['state'], 'stopped_precheck', term3)
        self.assertIn('not recorded', term3['detail']['reason'])
        self.assertNotIn('reserve', client3.calls)

    def test_9_log_fails_after_reservation_record(self):
        class LogFails(StubPilot):
            def log(self, kind, **row):
                if kind == 'reserved':
                    raise OSError('rows.jsonl cannot be written')
                return super().log(kind, **row)

        env = Env(self.base)
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(LogFails, 'pilot', client)
        row = env.rows()[0]
        self.assertEqual(term['reservation']['token'], row['token'], term)  # the terminal carries the identity
        with open(os.path.join(env.wd, 'reservations', 'reservation_%s.json' % PILOT), 'rb') as fh:
            rec = json.loads(fh.read().decode('utf-8'))
        self.assertEqual((rec['token'], rec['task_id'], rec['output_root']), (row['token'], row['task_id'], env.out(PILOT)))
        self.assertEqual(rec['reservation_bytes'], row['reserved_bytes'])
        self.assertEqual(term['state'], 'held')
        self.assertIn('rows.jsonl cannot be written', term['detail']['error'])

    def test_10_failure_before_any_output_makes_empty_root_and_holds(self):
        class FailsEarly(StubPilot):
            def repack(self, rid, limit):
                raise RuntimeError('failed before repack_h5 made anything')

        env = Env(self.base)
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(FailsEarly, 'pilot', client)
        self.assertEqual(term['state'], 'held', term)
        self.assertTrue(term['detail']['empty_root_made'])
        self.assertEqual(os.listdir(env.out(PILOT)), [])  # an empty root directory
        row = env.rows()[0]
        self.assertEqual((row['state'], row['actual_written_bytes']), ('HELD', term['detail']['actual_bytes']))
        self.assertEqual(term['reservation']['token'], row['token'])

    def test_11_deadline_passed_before_the_first_root(self):
        env = Env(self.base)
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(job_repack.Job, 'rest', client, over={'deadline_s': 0})
        self.assertEqual(term['state'], 'deadline_before_' + SPEC3[1][0], term)
        self.assertNotIn('reserve', client.calls)
        self.assertEqual(env.rows(), [])
        self.assertEqual(os.listdir(env.fx.out), [])

    def test_12_lock_exists(self):
        env = Env(self.base)
        os.makedirs(env.wd)
        with open(os.path.join(env.wd, 'repack.lock.pilot_job01'), 'xb') as fh:
            fh.write(b'{"job_dir": "elsewhere"}')
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(StubPilot, 'pilot', client)  # its lock_tag is pilot_job01
        self.assertEqual(term['state'], 'stopped_locked', term)
        self.assertEqual(term['detail']['reason'], 'this lock already exists')
        self.assertEqual(client.calls, [])  # nothing asked of the ledger
        # another start's lock whose job has no terminal file stops the next start too
        _code, term2, _job = env.run(StubPilot, 'pilot', StandIn(env.scheduler))
        self.assertEqual(term2['state'], 'stopped_locked', term2)
        self.assertEqual((term2['detail']['lock'], term2['detail']['reason']), ('repack.lock.pilot_job01', 'its job has no terminal file'))
        self.assertFalse(os.path.exists(os.path.join(env.wd, 'repack.lock.pilot_job02')))
        self.assertEqual(os.listdir(env.fx.out), [])

    def test_13_pilot_short_read_inconclusive(self):
        class Short(StubPilot):
            short_by = 1

        env = Env(self.base)
        client = StandIn(env.scheduler)
        _code, term, _job = env.run(Short, 'pilot', client)
        self.assertEqual(term['state'], 'pilot_inconclusive', term)
        self.assertTrue(any('samples read' in r for r in term['detail']['invalid_reasons']))
        self.assertTrue(env.done(PILOT))  # the data is still written
        self.assertEqual([r['state'] for r in env.rows()], ['COMMITTED'])

    def test_14_reconciled_reserve_then_log_fails(self):
        class LogFails(StubPilot):
            def log(self, kind, **row):
                if kind == 'reserve_reconciled':
                    raise OSError('rows.jsonl cannot be written')
                return super().log(kind, **row)

        env = Env(self.base)
        client = StandIn(env.scheduler, lost={'reserve'})
        _code, term, _job = env.run(LogFails, 'pilot', client)
        row = env.rows()[0]
        self.assertEqual(client.calls.count('reserve'), 1)
        with open(os.path.join(env.wd, 'reservations', 'reservation_%s.json' % PILOT), 'rb') as fh:
            rec = json.loads(fh.read().decode('utf-8'))
        self.assertEqual((rec['token'], rec['confirmed_by']), (row['token'], 'status'))  # written before the failing log row
        self.assertEqual(term['reservation']['token'], row['token'], term)
        self.assertEqual(term['state'], 'held')

    def test_15_deadline_crossed_during_status(self):
        env = Env(self.base)
        clock = {'now': 0.0}

        class SlowStatus(StubPilot):
            def status(self):
                st = super().status()
                if self.where['step'] == 'status_gate':
                    clock['now'] += 100.0  # the deadline passes while the status is read
                return st

        client = StandIn(env.scheduler)
        _code, term, _job = env.run(SlowStatus, 'pilot', client, over={'deadline_s': 50}, clock=lambda: clock['now'])
        self.assertEqual(term['state'], 'deadline_before_' + PILOT, term)
        self.assertEqual(term['detail']['after'], 'status')
        self.assertNotIn('reserve', client.calls)
        self.assertEqual(env.rows(), [])

    def test_16_process_lock_held_elsewhere(self):
        env = Env(self.base)
        os.makedirs(env.wd)
        code = ('import fcntl, os, sys, time\nfd = os.open(sys.argv[1], os.O_RDWR | os.O_CREAT, 0o644)\n'
                'fcntl.flock(fd, fcntl.LOCK_EX)\nprint("held", flush=True)\ntime.sleep(120)\n')
        holder = subprocess.Popen([sys.executable, '-c', code, os.path.join(env.wd, 'repack.process.lock')], stdout=subprocess.PIPE)
        try:
            self.assertEqual(holder.stdout.readline().strip(), b'held')
            client = StandIn(env.scheduler)
            _code, term, _job = env.run(StubPilot, 'pilot', client)
        finally:
            holder.kill()
            holder.wait()
            holder.stdout.close()
        self.assertEqual(term['state'], 'stopped_locked', term)
        self.assertEqual(term['detail']['lock'], 'repack.process.lock')
        self.assertEqual(client.calls, [])
        self.assertFalse(any(n.startswith('repack.lock.') for n in os.listdir(env.wd)))  # the per-start lock was not taken

    def test_17_overrun_failure_records_close_occupancy(self):
        import repack_h5
        real = repack_h5.repack_root

        def final_over(*args, **kw):  # as repack_h5 does on final_over_limit: print the row, raise with result=row
            row = dict(real(*args, **kw), final_over_limit=True)
            print(json.dumps(row, sort_keys=True), flush=True)
            raise repack_h5.OverrunStop('root %s: final occupancy over the limit; files kept' % row['root_id'], result=row)

        env = Env(self.base)
        client = StandIn(env.scheduler)
        repack_h5.repack_root = final_over
        try:
            _code, term, job = env.run(StubPilot, 'pilot', client)
        finally:
            repack_h5.repack_root = real
        self.assertEqual(term['state'], 'held', term)
        d = term['detail']
        self.assertTrue(d['overrun_stop'])
        for key in ('u_before_close', 'u_after_close'):
            self.assertIsInstance(d['overrun_result'][key], int)
            self.assertEqual(d['occupancy_close'][key], d['overrun_result'][key])
        self.assertTrue(d['occupancy_close']['final_over_limit'])
        failure = next(r for r in job_rows(job) if r['kind'] == 'write_failure')
        self.assertEqual(failure['occupancy_close'], d['occupancy_close'])
        with open(os.path.join(job.jd, 'repack_%s.out' % PILOT), 'rb') as fh:
            kept = fh.read().decode('utf-8')
        self.assertIn('u_before_close', kept)  # repack_h5's stdout kept
        self.assertIn('# error OverrunStop', kept)

        # repack_h5 36560d15: the gate stop before file_list.pkl (0.h5 already closed) carries the row in OverrunStop.result
        real_check = repack_h5.Gate.check

        def stop_at_file_list(gate, bound, where):
            if where == 'file_list.pkl':
                raise repack_h5.OverrunStop('root %s: before %s, forced by the test' % (gate.rid, where))
            return real_check(gate, bound, where)

        base2 = os.path.join(self.base, 'second')
        os.mkdir(base2)
        env2 = Env(base2)
        repack_h5.Gate.check = stop_at_file_list
        try:
            _code, term2, _job = env2.run(StubPilot, 'pilot', StandIn(env2.scheduler))
        finally:
            repack_h5.Gate.check = real_check
        d2 = term2['detail']
        self.assertEqual(term2['state'], 'held', term2)
        self.assertEqual(d2['overrun_result']['stopped_before'], 'file_list.pkl')
        self.assertFalse(os.path.exists(os.path.join(env2.out(PILOT), 'file_list.pkl')))
        for key in ('u_before_close', 'u_after_close'):
            self.assertIsInstance(d2['occupancy_close'][key], int)
            self.assertEqual(d2['occupancy_close'][key], d2['overrun_result'][key])

    def test_18_zero_sample_read_inconclusive(self):
        class ZeroRead(StubPilot):
            def loader_pass(self, rid, override, h5_path, keys, just_before):
                drop_cache(h5_path)
                at_start = just_before()
                return dict(job_repack.pass_summary([], list(range(len(keys))), [], 0.0, os.path.getsize(h5_path), len(keys)),
                            h5_path=h5_path, override=override, resident_at_start=at_start)

        env = Env(self.base)
        _code, term, _job = env.run(ZeroRead, 'pilot', StandIn(env.scheduler))
        self.assertEqual(term['state'], 'pilot_inconclusive', term)
        with open(os.path.join(env.wd, 'pilot', 'throughput.json'), 'rb') as fh:
            tp = json.loads(fh.read().decode('utf-8'))
        for label in ('new', 'old'):
            p = tp['pass_' + label]
            self.assertEqual((p['samples'], p['getitem_p50_s'], p['getitem_p90_s'], p['samples_per_s']), (0, None, None, None))


if __name__ == '__main__':
    unittest.main()
