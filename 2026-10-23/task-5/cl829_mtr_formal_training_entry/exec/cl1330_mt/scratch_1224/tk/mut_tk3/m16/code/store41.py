"""First read of MTR WOMD, parent process: the private store. Offline candidate, issues nothing, opens no source.
It guarantees, for every file written through it:
  - a name is created once and never written over; all bytes are written and synced before a digest is returned
  - a folder is this user's own, not reached through a link, and on Linux 0700; a file is 0600, regular, with one link
  - a record stands under its own name only after it was read back whole and its digest and size agreed. Until then, and
    for good if it fails or the process is killed, its bytes stand under <arm>.unsealed in the same folder.
    check_records42.latest() knows only <arm> and <arm>_<k>: it never takes a partial file for a record, also not
    when the partial name has the highest number; it tells of it in a HELD line. Nothing is deleted.
  - one sink holds one seed; F and C have one try, the records beside them any free number from 2 on
  - an aggregate member is one of the eight registered names, bound once, by the digest of the bytes on disk
It does not guarantee: that the bytes reached the medium (the second reading may come from the system's cache); anything
against another process of the same user; owner, mode, link-free opening and folder sync on Windows, where they do not
exist (POSIX is False: rehearsal only). When put() cannot finish a file, the name is free again and what was written stands
beside it as <name>.unfinished_<k>; only a killed process, or a rename that fails too, leaves a part under the name itself.
Every refusal is Refused(word): a fixed word, never a value or a name of a scene. A fault of the disk stays an OSError, and a
name that exists is FileExistsError, one of them: the callers tell it apart."""
import json
import os
import re
import stat
from hashlib import sha256
from pathlib import Path

POSIX = os.name == 'posix'
EXTRA = getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0)
ARMS = ('F', 'C', 'F_product', 'F_statistics', 'F_acted', 'F_decision', 'F_gain', 'F_pick', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile')
NAME = re.compile('F|C|(?:%s)(?:_(?:[2-9]|[1-9][0-9]+))?' % '|'.join(ARMS[2:]))
MEMBERS = ('MTR_F_MAIN_PRIVATE.tsv', 'MTR_F_SUPPLEMENT_PRIVATE.tsv', 'MTR_C_STATUS.json', 'MTR_F_STATISTICS_PRIVATE.json',
           'MTR_F_PROJECTION_PRIVATE.json', 'MTR_F_PROFILE_PRIVATE.json', 'MTR_F_ENDPOINT_PRIVATE.json', 'MTR_F_EXIT.json')


class Refused(ValueError):
    pass


def need(ok, category):
    if not ok:
        raise Refused(category)


def wire(x):
    return (json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')


def sha(b):
    return sha256(b).hexdigest()


def digest(h):
    return type(h) is str and re.fullmatch('[0-9a-f]{64}', h) is not None and len(set(h)) > 1


def named(arm):
    return type(arm) is str and NAME.fullmatch(arm) is not None


def owned(st, mode):
    return not POSIX or st.st_uid == os.geteuid() != 0 and stat.S_IMODE(st.st_mode) == mode


def private(path):
    p = Path(path)
    try:
        st, same = p.lstat(), p.is_absolute() and p.resolve(strict=True) == p
    except OSError:
        raise Refused('folder') from None
    need(same and stat.S_ISDIR(st.st_mode), 'folder')
    need(owned(st, 0o700), 'folder_rights')
    return p


def sync(folder):
    if POSIX:
        fd = os.open(folder, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def fresh(parent, name):
    parent = private(parent)
    need(type(name) is str and re.fullmatch('[A-Za-z0-9][A-Za-z0-9._-]*', name), 'name')
    p = parent / name
    p.mkdir(mode=0o700)
    private(p)
    sync(parent)
    return p


def create(path):
    return os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | EXTRA, 0o600), 'wb', 0)


def write_all(f, data):
    """The file is not buffered: what a call returns as written has left the process."""
    view, n = memoryview(data), 0
    while n < len(view):
        k = f.write(view[n:])
        need(k, 'written')
        n += k
    return n


def aside(p):
    k = 1
    while os.path.lexists(p.with_name('%s.unfinished_%d' % (p.name, k))):
        k += 1
    try:
        os.rename(p, p.with_name('%s.unfinished_%d' % (p.name, k)))
    except OSError:
        pass


def put(path, data):
    need(type(data) is bytes and data, 'bytes')
    p = Path(path)
    f = create(p)
    try:
        with f:
            write_all(f, data)
            os.fsync(f.fileno())
        sync(p.parent)
    except BaseException:
        aside(p)
        raise
    return sha(data)


def opened(path):
    """For reading: a regular file of this user with one link and, on Linux, mode 0600."""
    try:
        st = os.lstat(path)
        need(stat.S_ISREG(st.st_mode) and st.st_nlink == 1, 'file')
        need(owned(st, 0o600), 'file_rights')
        f = os.fdopen(os.open(path, os.O_RDONLY | EXTRA), 'rb')
    except OSError:
        raise Refused('file') from None
    if not os.path.samestat(st, os.fstat(f.fileno())):
        f.close()
        raise Refused('file')
    return f


def checked(path, pin):
    need(digest(pin), 'digest')
    with opened(path) as f:
        data = f.read()
    need(sha(data) == pin, 'digest')
    return data


def read_json(path, pin=None):
    if pin is None:
        with opened(path) as f:
            data = f.read()
    else:
        data = checked(path, pin)
    try:
        x = json.loads(data)
        same = wire(x) == data
    except ValueError:
        same = False
    need(same, 'canonical')
    return x


class Handle:
    """One record on its way. state: open, closed, sealed, failed."""

    def __init__(self, folder, arm, log):
        self.folder, self.arm, self.log = folder, arm, log
        self.path, self.n, self.state = folder / (arm + '.unsealed'), 0, 'open'
        self.f = create(self.path)

    def write(self, b):
        need(self.state == 'open', 'closed')
        need(type(b) is bytes, 'bytes')
        n = write_all(self.f, b)                                             # nothing for an empty block: a window without neighbours
        self.n += n
        return n

    def seal_and_verify(self, token):
        need(self.state == 'open', 'closed')
        need(digest(token), 'digest')
        os.fsync(self.f.fileno())
        self.f.close()
        self.state = 'closed'
        d, n = sha256(), 0
        with opened(self.path) as f:
            for b in iter(lambda: f.read(1 << 20), b''):
                d.update(b)
                n += len(b)
        need((d.hexdigest(), n) == (token, self.n), 'sealed_bytes')
        self.move(self.arm)
        self.log(dict(event='sealed', arm=self.arm, sha256=token, bytes=n))
        self.state = 'sealed'
        return token

    def move(self, name):
        to = self.folder / name
        need(not os.path.lexists(to), 'name_taken')
        os.rename(self.path, to)
        self.path = to
        sync(self.folder)

    def abandon(self):
        """A record that is sealed stays. One whose log line failed goes back under the other name."""
        if self.state in ('sealed', 'failed'):
            return
        self.state = 'failed'
        self.f.close()
        if self.path.name == self.arm:
            self.move(self.arm + '.unsealed')
        sync(self.folder)


class Sink:
    """What staged_r11 writes to. folder: from fresh(), still empty. log(dict): the administrative record, outside the folder."""

    def __init__(self, folder, log):
        self.folder, self.log = private(folder), log
        need(callable(log), 'log')
        need(not os.listdir(self.folder), 'not_empty')
        self.seed, self.begun = None, {}

    def begin_exclusive(self, seed, arm):
        need(named(arm), 'arm')
        need(arm not in self.begun, 'begun')
        need(type(seed) is int and self.seed in (None, seed), 'seed')
        h = Handle(self.folder, arm, self.log)
        self.seed, self.begun[arm] = seed, h
        return h

    def failed(self, seed, arm, kind):
        """'fit', or an arm that was never begun: the log line and nothing else, and no exception even if the log fails."""
        h = self.begun.get(arm) if type(arm) is str else None
        if h:
            h.abandon()
        try:
            self.log(dict(event='failed', arm=arm if arm == 'fit' or named(arm) else 'unnamed',
                          kind=kind if type(kind) is str and kind.isidentifier() else 'unnamed'))
        except Exception:
            if h:
                raise
        need(h is None or seed == self.seed, 'seed')


class Aggregate:
    """origin and store of mtr_sink40.finish(). folder: private, for the eight members only."""

    def __init__(self, folder):
        self.root, self.bound = private(folder), []

    def verified_private_aggregate_root(self):
        return private(self.root)

    def member(self, path):
        p = Path(path)
        need(p.parent == self.root and p.name in MEMBERS, 'member')
        return p

    def put(self, path, data):
        return put(self.member(path), data)

    def sync(self, folder):
        need(Path(folder) == self.root, 'folder')
        sync(self.root)

    def checked(self, path, pin):
        return checked(self.member(path), pin)

    def bind_aggregate_member(self, name, pin):
        need(name in MEMBERS and name not in [k for k, _ in self.bound], 'member')
        checked(self.root / name, pin)
        self.bound.append((name, pin))
        return True
