#!/usr/bin/env python3
"""CL v0.99 controlled stop, formal branch only (RULINGS_2026-11-02_1423 part one, points 1-5).

A stop request is a separately approved server write: one file at a control path bound in the config before the run, outside the
output root.  This module only reads it.  It never creates, renames, truncates or removes anything, and it is consulted at one
place only: at the end of an epoch, after that epoch's checkpoint is saved, read back by SHA and registered in the lineage.  No
signal, no in-batch stop, no thread or daemon.  Whether Lightning then stops is the trainer's business; the entry checks the
outcome afterwards (train_entry three-way terminal state).

A request takes effect only if it is whole, small, a plain regular file with one link, and names exactly this run: run identity,
run id and branch id.  Anything else is recorded and has no effect.  A request present at start refuses the start.  This is a
planned early interruption when it works; it does not stop at once, cannot help a hung process, and grants no resume."""
import errno
import hashlib
import json
import os
import re
import stat

SCHEMA = 'cl99-stop-request-v1'
MAX_BYTES = 4096
REQUEST_KEYS = ('schema', 'run_identity', 'run_id', 'branch_id', 'request_id')
REQUEST_ID_RE = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$')
CONFIG_KEYS = ('control_path',)


class StopRefused(RuntimeError):
    pass


def config_problem(value):
    """The config form: {control_path}, an absolute normal path to the request file.  Where it may be is checked against the output root at start."""
    if not isinstance(value, dict) or set(value) != set(CONFIG_KEYS):
        return 'must be exactly {control_path}'
    path = value['control_path']
    if not isinstance(path, str) or not path or not os.path.isabs(path) or os.path.normpath(path) != path:
        return 'control_path must be a normal absolute path'
    return None


def _inside(root, path):
    base = os.path.normcase(os.path.abspath(root))
    full = os.path.normcase(os.path.abspath(path))
    return full == base or full.startswith(base.rstrip(os.sep) + os.sep)


def check_at_start(value, output_dir):
    """Before the reservation and the root: the control path is outside the output root and nothing is there yet (point 4).  Returns its record."""
    problem = config_problem(value)
    if problem:
        raise StopRefused('controlled_stop: %s' % problem)
    path = value['control_path']
    if _inside(output_dir, path) or _inside(path, output_dir):
        raise StopRefused('controlled_stop: control path %s is inside or above the output root %s' % (path, output_dir))
    real_parent = os.path.realpath(os.path.dirname(path))
    if _inside(output_dir, real_parent):
        raise StopRefused('controlled_stop: the control directory resolves into the output root: %s' % real_parent)
    if os.path.lexists(path):
        raise StopRefused('controlled_stop: a request is already at %s before the start; an old request refuses the run' % path)
    return {'control_path': path, 'present_at_start': False, 'max_bytes': MAX_BYTES, 'schema': SCHEMA}


def read_request(path):
    """One bounded read without following a link.  Returns (state, facts): absent, invalid or a parsed document; never raises on what it finds."""
    try:
        before = os.lstat(path)
    except FileNotFoundError:
        return 'absent', {}
    except OSError as exc:
        return 'invalid', {'why': 'lstat failed: %s' % type(exc).__name__}
    facts = {'size': before.st_size, 'mode': oct(before.st_mode), 'nlink': before.st_nlink}
    if stat.S_ISLNK(before.st_mode):
        return 'invalid', dict(facts, why='a link, not a request file')
    if not stat.S_ISREG(before.st_mode):
        return 'invalid', dict(facts, why='not a regular file')
    if before.st_nlink != 1:
        return 'invalid', dict(facts, why='%d hard links' % before.st_nlink)
    if before.st_size > MAX_BYTES:
        return 'invalid', dict(facts, why='%d bytes, over %d' % (before.st_size, MAX_BYTES))
    flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0)
    try:
        fd = os.open(path, flags)
    except OSError as exc:
        why = 'a link, not a request file' if exc.errno == errno.ELOOP else 'open failed: %s' % type(exc).__name__
        return 'invalid', dict(facts, why=why)
    try:
        after = os.fstat(fd)
        if (after.st_dev, after.st_ino) != (before.st_dev, before.st_ino) or not stat.S_ISREG(after.st_mode) or after.st_nlink != 1:
            return 'invalid', dict(facts, why='the file changed between look and open')
        chunks, total = [], 0
        while total <= MAX_BYTES:
            block = os.read(fd, MAX_BYTES + 1 - total)
            if not block:
                break
            chunks.append(block)
            total += len(block)
    finally:
        os.close(fd)
    data = b''.join(chunks)
    facts['content_sha256'] = hashlib.sha256(data).hexdigest()
    facts['read_bytes'] = len(data)
    if len(data) > MAX_BYTES or len(data) != before.st_size:
        return 'invalid', dict(facts, why='not read whole within %d bytes' % MAX_BYTES)
    try:
        doc = json.loads(data.decode('utf-8'))
    except (UnicodeDecodeError, ValueError):
        return 'invalid', dict(facts, why='not JSON')
    return 'read', dict(facts, document=doc)


def judge(doc, identity):
    """Problems of a parsed request against this run: an empty list is an effective request."""
    if not isinstance(doc, dict) or set(doc) != set(REQUEST_KEYS):
        return ['keys must be exactly %s' % (REQUEST_KEYS,)]
    problems = []
    if doc['schema'] != SCHEMA:
        problems.append('schema %r' % (doc['schema'],))
    for key in ('run_identity', 'run_id', 'branch_id'):
        if doc[key] != identity[key]:
            problems.append('%s %r is not this run' % (key, doc[key]))
    if not isinstance(doc['request_id'], str) or not REQUEST_ID_RE.match(doc['request_id']):
        problems.append('request_id %r has another form' % (doc['request_id'],))
    return problems


class StopWatch:
    """Consulted by the publisher once per published epoch, after the lineage line and its accounting.  Holds what it saw; writes nothing itself."""

    def __init__(self, control, identity, events, target_epochs):
        self.path = control['control_path']
        self.identity = dict(identity)
        self.events = events
        self.target = target_epochs
        self.accepted = None
        self.seen = {}

    def at_epoch_boundary(self, epoch):
        """True when this run should stop after `epoch`.  A request seen at the target epoch changes nothing: the run is finishing anyway."""
        if self.accepted is not None:
            return True
        state, facts = read_request(self.path)
        if state == 'absent':
            return False
        doc = facts.pop('document', None)
        problems = [facts['why']] if state == 'invalid' else judge(doc, self.identity)
        key = (facts.get('content_sha256'), tuple(problems))
        row = dict(facts, kind='controlled_stop_seen', epoch=epoch, control_path=self.path, problems=problems,
                   request_id=doc.get('request_id') if isinstance(doc, dict) else None)
        if problems:
            if key not in self.seen:  # one row per distinct content and reason, so a stale file cannot flood the log
                self.seen[key] = epoch
                self.events(dict(row, effective=False))
            return False
        if epoch >= self.target:
            self.events(dict(row, effective=False, note='seen at the target epoch: the run finishes normally'))
            return False
        self.accepted = dict(row, effective=True)
        self.accepted.pop('kind')
        self.events(dict(row, kind='controlled_stop_accepted', effective=True,
                         note='stop after this complete epoch; a planned early interruption, not a finished run; no resume is granted by it'))
        return True
