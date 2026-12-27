"""Parent side of the forward child: requests keep their identity, a dead or silent child is replaced and only the
unanswered requests are sent again (dispatch CL1020-29 section 0: the child may be retried, the label file is not
reopened).  The child is always a fresh exec (subprocess, close_fds), so it never shares this process's memory."""
import json
import select
import subprocess
import time

import numpy as np

from wmo_child import read_frame, write_frame


class ChildGone(RuntimeError):
    pass


class PoolStop(RuntimeError):
    """Every command failed more often than allowed; the caller stops (labels are not reopened)."""


PIPE_SAFE = 32768                                            # half of the default 64 KiB pipe


class ForwardPool:
    """cmds: commands in order of preference (GPU child, then CPU child).  A command may fail `max_restarts` times; the
    next failure moves on to the next command, so a lost or full GPU does not cost the one label access."""

    def __init__(self, cmds, log_path, max_restarts=3, reply_timeout=300.0, start_timeout=900.0, window=4, backoff=20.0,
                 on_event=None):
        # reply_timeout: one window, at most a few hundred combinations, took < 1 s on either device in the dev run;
        # 300 s is more than 100 times that and only guards against a hung child.  start_timeout: three model loads
        # plus CUDA start.
        self.cmds, self.at, self.log_path, self.backoff = [list(c) for c in cmds], 0, log_path, float(backoff)
        self.max_restarts, self.reply_timeout, self.start_timeout, self.window = max_restarts, reply_timeout, start_timeout, window
        self.on_event = on_event or (lambda *a, **k: None)
        self.restarts = 0                                    # failures of the current command (start failures included)
        self.failures = 0                                    # all failures
        self.generation = 0
        self.p = None
        self.items = 0
        self.identities = None
        self.probe = None
        self._next = 0
        self.pipe_bytes = PIPE_SAFE

    # ---------------------------------------------------------------------------------------------- process
    def _read(self, timeout):
        r, _, _ = select.select([self.p.stdout.fileno()], [], [], timeout)
        if not r:
            raise ChildGone('silent for %.0f s' % timeout)
        doc, raw = read_frame(self.p.stdout)
        if doc is None or (doc.get('nbytes') and raw is None):
            raise ChildGone('end of stream')
        return doc, raw

    def _start(self):
        with open(self.log_path, 'ab') as log:
            # bufsize 0: select() and read() see the same bytes
            self.p = subprocess.Popen(self.cmds[self.at], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=log, close_fds=True, bufsize=0)
        self.on_event('child_started', pid=self.p.pid, command=self.at, failures=self.failures)
        doc, _ = self._read(self.start_timeout)
        if 'probe' in doc:
            self.probe = doc
            doc, _ = self._read(self.start_timeout)
        if not doc.get('ready'):
            raise ChildGone('no ready frame')
        ck = {s: v['checkpoint_sha256'] for s, v in doc['identities'].items()}
        if self.identities is not None and ck != {s: v['checkpoint_sha256'] for s, v in self.identities.items()}:
            raise PoolStop('the new child loaded other models')
        self.identities = doc['identities']
        self.generation += 1
        self.on_event('child_ready', pid=self.p.pid, load_seconds=doc.get('load_seconds'))

    def _drop(self):
        p, self.p = self.p, None
        if p is None:
            return
        for s in (p.stdin, p.stdout):
            try:
                s.close()
            except OSError:
                pass
        if p.poll() is None:
            p.kill()                                         # only this object's own child
        try:
            p.wait(timeout=60)
        except subprocess.TimeoutExpired:
            pass
        self.on_event('child_gone', pid=p.pid, returncode=p.returncode)

    def _failed(self, e, unanswered):
        self.on_event('child_failed', reason=type(e).__name__, detail=str(e)[:80], unanswered=unanswered)
        self._drop()
        self.restarts += 1
        self.failures += 1
        if self.restarts > self.max_restarts:
            if self.at + 1 >= len(self.cmds):
                raise PoolStop('every forward command failed; %d failures' % self.failures)
            self.at, self.restarts = self.at + 1, 0
            self.on_event('next_command', command=self.at)
        time.sleep(self.backoff * self.restarts)

    def ensure(self):
        while self.p is None or self.p.poll() is not None:
            if self.p is not None:
                self._failed(ChildGone('exited'), 0)
                continue
            try:
                self._start()
            except (ChildGone, OSError, ValueError) as e:     # json errors are ValueError
                self._failed(e, 0)

    def close(self):
        if self.p is not None and self.p.poll() is None:
            try:
                write_frame(self.p.stdin, {'stop': True})
                self.p.stdin.close()
                self.p.wait(timeout=60)
            except (OSError, subprocess.TimeoutExpired):
                pass
        self._drop()

    # ---------------------------------------------------------------------------------------------- requests
    @staticmethod
    def _decode(doc, raw, seeds):
        res, off = {}, 0
        for s in seeds:
            m = len(seeds[s])
            traj = np.frombuffer(raw, np.float32, m * 360, off).reshape(m, 6, 30, 2); off += m * 360 * 4
            prob = np.frombuffer(raw, np.float32, m * 6, off).reshape(m, 6); off += m * 6 * 4
            res[s] = (traj, prob)
        if off != len(raw) or not all(np.isfinite(t).all() and np.isfinite(p).all() for t, p in res.values()):
            raise ChildGone('reply payload')
        return res

    def run(self, jobs, deliver):
        """jobs: iterable of (tag, pos, {seed: [key]}), no empty job; deliver(tag, pos, {seed: (traj, probs)}) exactly
        once per job in submission order, whatever the number of retries.  Only pipe traffic is retried: an error in the
        job iterator or in deliver belongs to the caller and passes through."""
        it = iter(jobs)
        pending = []                                         # [(id, tag, pos, seeds)] in submission order
        sent, sent_gen = 0, None                             # how many of `pending` this child generation has received
        done = False
        size = {}                                            # request id -> bytes on the pipe
        while True:
            while not done and len(pending) < self.window:
                try:
                    tag, pos, seeds = next(it)
                except StopIteration:
                    done = True
                    break
                seeds = {str(s): [[list(map(int, k[0])), [list(map(int, x)) for x in k[1]]] for k in ks]
                         for s, ks in seeds.items() if len(ks)}
                if not seeds:
                    raise RuntimeError('empty forward job')
                pending.append((self._next, tag, pos, seeds))
                size[self._next] = 96 + len(json.dumps(seeds, separators=(',', ':')))
                self._next += 1
            if not pending:
                return
            try:
                self.ensure()
                if sent_gen != self.generation:              # a new child: everything unanswered goes out again
                    sent, sent_gen = 0, self.generation
                for rid, _, pos, seeds in pending[sent:]:
                    # the child reads nothing while it writes a reply: what waits behind the request in work must fit
                    # into the pipe, otherwise both sides block for ever (v3 had no such limit)
                    if sent and sum(size[x[0]] for x in pending[1:sent]) + size[rid] > self.pipe_bytes:
                        break
                    write_frame(self.p.stdin, {'id': rid, 'pos': int(pos), 'seeds': seeds})
                    sent += 1
                doc, raw = self._read(self.reply_timeout)
                rid, tag, pos, seeds = pending[0]
                if doc.get('id') != rid or int(doc['pos']) != int(pos) or set(doc['seeds']) != set(seeds) or \
                        any(int(doc['seeds'][s]) != len(seeds[s]) for s in seeds):
                    raise ChildGone('reply does not match the request')
                res = self._decode(doc, raw, seeds)
            except (ChildGone, OSError, ValueError, KeyError) as e:
                self._failed(e, len(pending))                # raises PoolStop after max_restarts
                continue
            size.pop(pending.pop(0)[0])
            sent -= 1
            self.items += sum(len(v) for v in seeds.values())
            deliver(tag, pos, res)