"""Pure, PC-only review material. Does not run, install, issue, obtain keys or approve."""
from hashlib import sha256
from pathlib import PurePosixPath
from typing import NamedTuple
import re

SUBDIR = 'cl1328_wf_origin/p12_29h/fit_h/29i/29j'
TEMPLATE = '77c5be73588c74d011476bbbf68b190df9f1d84cdd18a89f0bee43fc97ea93a7'
LIST = '2a5ce67003f9ac21505358ba1e4ad9094875a29be5316adfa79010d6b2bd84d2'
SUPERVISOR = 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py'
SUP_SHA256 = 'ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e'
WORKER = SUBDIR+'/wf_worker_j.py'
PROVIDER = SUBDIR+'/wf_authority_j.py'
CELL = 'Wayformer'
ADMIN = ('terminal','worker_exit','stages','sample_misses','unmeasured','failed_stages')
STAGE = ('seconds','tree_peak_rss_bytes','misses','status')
RESULT_FILES = ()


class Review(NamedTuple):
    worker_bytes: bytes
    sources: tuple
    argv: tuple


def need(ok):
    if not ok:
        raise ValueError('WF_J_REVIEW')


def absolute(name):
    need(type(name) is str and name.startswith('/') and not name.startswith('//')
         and '\x00' not in name and '\n' not in name and '\r' not in name
         and '..' not in PurePosixPath(name).parts and str(PurePosixPath(name)) == name and name!='/')
    return name


def material(template, runtime, approved_root, interpreter, provider_sha256):
    """Supply the two unmodified code artifacts and an external public source pin.
    All paths are POSIX. The root is the approved mirror of the task tree.
    No credential or authority bytes. Exactly one literal is replaced in-memory.
    """
    root=absolute(approved_root)
    exe=absolute(interpreter)
    need(type(template) is bytes and sha256(template).hexdigest()==TEMPLATE)
    need(type(runtime) is bytes and sha256(runtime).hexdigest()==LIST)
    need(type(provider_sha256) is str and re.fullmatch('[0-9a-f]{64}',provider_sha256))
    marker=b'\nPROVIDER_SHA256 = None\n'
    need(template.count(marker)==1)
    image=template.replace(marker,b"\nPROVIDER_SHA256 = '"+provider_sha256.encode('ascii')+b"'\n")
    paths=[(f,h) for role,i,f,h in (row.split('\t') for row in runtime.decode('utf8').splitlines()[1:])]
    need(len(paths)==31 and (SUPERVISOR,SUP_SHA256) in paths)
    paths.extend(((WORKER,sha256(image).hexdigest()),(PROVIDER,provider_sha256)))
    need(len(dict(paths))==len(paths))
    sources=tuple((absolute(root+'/'+f),h) for f,h in paths)
    argv=(exe,'-I','-B',root+'/'+WORKER,'--p12-meter-worker',CELL)
    return Review(image,sources,argv)


def match(review, observed_sources, observed_executable):
    """Check the operator's separately authenticated software manifest.
    Return only the inputs to the one existing supervisor. This is not a grant.
    """
    need(type(review) is Review and type(observed_sources) is tuple
         and observed_sources==review.sources and observed_executable==review.argv[0])
    return CELL,review.argv[3]
