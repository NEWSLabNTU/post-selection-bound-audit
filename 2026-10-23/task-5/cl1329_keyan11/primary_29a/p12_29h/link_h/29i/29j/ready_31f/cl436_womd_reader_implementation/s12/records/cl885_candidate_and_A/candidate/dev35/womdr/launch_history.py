"""External, bounded entry evidence for an individually launched reader process."""
import json
import os
from pathlib import Path
import stat
from contextlib import ExitStack

from .common import Stop, now


class LaunchHistory:
    def __init__(self, path, root, step, seed, mode):
        self.path = Path(path)
        history = self.path.resolve()
        root = Path(root).resolve()
        if not self.path.is_absolute() or self.path != history or root == history or root in history.parents:
            raise Stop('launch_history', 'history must be an external canonical path')
        self.binding = dict(step=step, seed=seed, mode=mode, run_root=str(root), pid=os.getpid())
        self.ordinal = 0
        self.append('entry', first=True)

    def append(self, event, first=False, **fields):
        row = dict(self.binding, event=event, ordinal=self.ordinal + 1, time=now(), **fields)
        with self.path.open('x' if first else 'a', encoding='utf-8') as f:
            f.write(json.dumps(row, sort_keys=True) + '\n')
            f.flush()
            os.fsync(f.fileno())
        if first and os.name == 'posix':
            fd = os.open(self.path.parent, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
        self.ordinal += 1


def regular_file(path):
    """Observe exact-file metadata without following a symlink or opening its body."""
    p = Path(path)
    if os.name != 'posix':  # Local fabricated fixtures.
        return stat.S_ISREG(p.lstat().st_mode)
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    with ExitStack() as stack:
        fd = os.open(p.anchor, flags)
        stack.callback(os.close, fd)
        for part in p.parts[1:-1]:
            fd = os.open(part, flags, dir_fd=fd)
            stack.callback(os.close, fd)
        return stat.S_ISREG(os.stat(p.name, dir_fd=fd, follow_symlinks=False).st_mode)


def annotation_exists(annotation, grant, release_digest, history):
    """Check the nominated annotation path, with durable intent and outcome records."""
    if not isinstance(annotation, str) or not os.path.isabs(annotation) or os.path.normpath(annotation) != annotation:
        raise Stop('existence_scope', 'annotation path is not canonical')
    if grant != {'identity': 'annotation', 'path': annotation, 'operation': 'exists_regular_file'} or history is None:
        raise Stop('existence_scope', 'annotation check is not designated in this release')
    binding = dict(release_sha256=release_digest, path_identity='annotation', operation='exists_regular_file')
    history.append('existence_begin', **binding)
    try:
        present = regular_file(annotation)
    except OSError:
        present = False
    history.append('existence_result', regular_file=present, **binding)
    if not present:
        raise Stop('existence_failed', 'designated annotation is absent or not a regular file')
