"""Local simulation of wait_training_end_s3.py v2 decisions with scripted poll readings (no SSH)."""
import importlib.util
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('wait_v2', HERE.parent/'wait_training_end_s3.py')


def reading(entry_alive=True, job_alive=True, terminal=None, epoch=97, ckpts=None, complete=None, console=0, pid_exists=None):
    complete = epoch if complete is None else complete
    ckpts = (['epoch=100-abc.ckpt'] if epoch == 100 else []) if ckpts is None else ckpts
    return dict(ok=True, entry_alive=entry_alive, pid_exists=entry_alive if pid_exists is None else pid_exists,
                job_alive=job_alive, terminal_exists=terminal is not None, terminal_state=terminal,
                latest_ckpt='epoch=%03d-abc.ckpt' % epoch, epoch100_ckpts=ckpts, checkpoint_complete=complete,
                last_ckpt_epoch=complete, last_ckpt_path='/r/runtime/x/checkpoints/epoch=%03d-abc.ckpt' % complete,
                console=dict(oom=0, traceback=console, nan=0, killed=0))


DONE = dict(entry_alive=False, job_alive=False, terminal='completed_finished', epoch=100)
FAIL = dict(ok=False, tail='ssh rc 255')


def run(seq):
    mod = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(mod)
    feed = iter(seq)
    sleeps = []
    mod.poll = lambda: dict(next(feed))
    mod.time.sleep = sleeps.append
    mod.LOG = pathlib.Path(tempfile.mkstemp(suffix='.jsonl')[1])
    mod.subprocess.run = lambda *a, **k: type('R', (), dict(returncode=0, stdout=b'', stderr=b''))()
    try:
        mod.main()
    except SystemExit as exc:
        return exc.code, sleeps
    except StopIteration:
        return 'ran-out', sleeps


class WaitLogic(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(run([reading(epoch=90), reading(epoch=99), reading(**DONE)])[0], 0)

    def test_terminal_late_while_wrapper_runs(self):
        code, sleeps = run([reading(epoch=99), reading(entry_alive=False, job_alive=True, epoch=100),
                            reading(entry_alive=False, job_alive=True, epoch=100), reading(**DONE)])
        self.assertEqual(code, 0)
        self.assertEqual(sleeps[1:3], [120, 120])

    def test_abnormal_terminal_state(self):
        bad = dict(DONE, terminal='failed_hold')
        self.assertEqual(run([reading(epoch=99), reading(**bad), reading(**bad)])[0], 10)

    def test_wrapper_gone_without_terminal(self):
        gone = dict(entry_alive=False, job_alive=False, terminal=None, epoch=100)
        self.assertEqual(run([reading(**gone), reading(**gone)])[0], 10)

    def test_console_error(self):
        bad = dict(DONE, console=1)
        self.assertEqual(run([reading(**bad), reading(**bad)])[0], 10)

    def test_two_epoch100_files(self):
        bad = dict(DONE, ckpts=['epoch=100-a.ckpt', 'epoch=100-b.ckpt'])
        self.assertEqual(run([reading(**bad), reading(**bad)])[0], 10)

    def test_false_gone_then_alive_continues(self):
        gone = dict(entry_alive=False, job_alive=False, terminal=None, epoch=97)
        self.assertEqual(run([reading(**gone), reading(epoch=97), reading(epoch=99), reading(**DONE)])[0], 0)

    def test_confirm_failed_is_not_a_verdict(self):
        gone = dict(entry_alive=False, job_alive=False, terminal=None, epoch=100)
        self.assertEqual(run([reading(**gone), FAIL, reading(**DONE)])[0], 0)

    def test_pid_reused(self):
        self.assertEqual(run([reading(**dict(DONE, pid_exists=True))])[0], 0)

    def test_five_minutes_after_95_even_on_failure(self):
        code, sleeps = run([reading(epoch=90), reading(epoch=96), FAIL, FAIL, reading(**DONE)])
        self.assertEqual(sleeps, [900, 300, 300, 300])
        self.assertEqual(code, 0)

    def test_rasdial_after_three_failures(self):
        code, sleeps = run([FAIL, FAIL, FAIL, FAIL, reading(**DONE)])
        self.assertEqual(code, 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
