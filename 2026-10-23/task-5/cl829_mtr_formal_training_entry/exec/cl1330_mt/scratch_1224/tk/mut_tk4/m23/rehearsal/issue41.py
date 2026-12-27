"""Rehearsal only: a complete made-up release for release41.check(), with made-up pages and the manifest of a code folder.
issue(folder, code_root, parts, **changes) -> (path, sha256)
  folder   made if it is not there. Each call writes into a new folder/issue_<k>: four pages that say they are made up, and RELEASE.json
  parts    inputs, ledgers, tables, labels, counts, as makeup41.build() returns them
  changes  top-level fields put in the place of the made-up ones: a value, a function of the present value, or DROP to leave the field out
Without changes the run's root is folder/issue_<k>/root, there is no spare root, no module, and rehearsal.root is the deepest folder that
holds the data and folder. It signs nothing: the page called signature is made up like the rest, and mode is always made-up unless a
change says otherwise; the pages of a real release are pinned in release41, so a document made here is refused there."""
import os
import socket
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE.parent / 'code') not in sys.path:
    sys.path.insert(0, str(HERE.parent / 'code'))
import release41
from store41 import POSIX, put, sha, wire

DROP = object()


def new(folder):
    folder = Path(folder)
    folder.mkdir(mode=0o700, exist_ok=True)
    folder, k = folder.resolve(), 1
    while os.path.lexists(folder / ('issue_%02d' % k)):
        k += 1
    here = folder / ('issue_%02d' % k)
    here.mkdir(mode=0o700)
    return here


def save(here, doc):
    data = wire(doc)
    put(here / 'RELEASE.json', data)
    return here / 'RELEASE.json', sha(data)


def places(x):
    """Every path in the entries of the data."""
    for k, v in x.items():
        if type(v) is dict:
            yield from places(v)
        elif k in ('path', 'root', 'npz_root'):
            yield v


def document(here, code_root, parts):
    code = release41.manifest(code_root)

    def page(name, *lines):
        return dict(path=str(here / name), sha256=put(here / name, ('\n'.join(('MADE UP, for a rehearsal only.',) + lines) + '\n').encode('utf-8')))
    registration = page('PAGE.md', *('%s %s' % (k, code.get(k, 'not in the code folder')) for k in release41.BOUND))
    python, numpy = release41.versions()
    exe = Path(sys.executable)
    now = time.time_ns()
    doc = dict(
        release41.TEMPLATE(), mode='made-up', run='rehearsal', host=socket.gethostname(), uid=os.getuid() if POSIX else 0,
        interpreter=dict(path=str(exe), sha256=release41.hashed(exe), python=python, numpy=numpy),
        valid_from_ns=now - 10 ** 9, expires_ns=now + 2 * 86400 * 10 ** 9, root=str(here / 'root'), spare_root='none',
        code_root=str(Path(code_root).resolve()), code=code,
        registration=dict(page=registration, signature=page('SIGNATURE.md', 'page ' + registration['sha256']), signed_by='nobody, made up'),
        science_lock=page('SCIENCE_LOCK.md'), owner_ruling=page('OWNER_RULING.md'),
        access_log=dict(path=str(here / 'NO_ACCESS_LOG.md'), instruction='rehearsal: write nothing to the shared log'),
        science=dict(tolerance=[1e-8, 1e-9], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'), poll_seconds=0.5,
        rehearsal=dict(root=os.path.commonpath([str(here.parent), *places(parts['inputs']), *places(parts['ledgers']), *places(parts['tables']), *places(parts['labels'])]),
                       files='disk', module='none', args={}))
    return dict(doc, **{k: parts[k] for k in ('inputs', 'ledgers', 'tables', 'labels', 'counts')})


def issue(folder, code_root, parts, **changes):
    here = new(folder)
    doc = document(here, code_root, parts)
    for k, v in changes.items():
        if v is DROP:
            del doc[k]
        else:
            doc[k] = v(doc[k]) if callable(v) else v
    return save(here, doc)
