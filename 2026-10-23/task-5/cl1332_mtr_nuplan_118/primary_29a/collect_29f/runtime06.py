"""P06/29F. Software callback only; no CLI, environment edits, or fallback reader.
The original receiver must supply the pinned witness module from the reviewed
loader. A PC rehearsal supplies an in-memory object whose measure is a stub.
"""
import hashlib
import json
import os
import stat
import sys

WITNESS_SHA = '74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158'
FIRST_SHA = '1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd'
PYTHON = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10'
BUNDLE = '/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01'
ROOTS = (BUNDLE,'/home/thsxw/cl131/cl149_gate','/home/thsxw/cl131/formal_s20261007/code')
EXPORTS = dict(PYTHONPATH=':'.join(ROOTS),PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1',
               OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',CUDA_VISIBLE_DEVICES='')
INNER = ('scoring_entries','access_io','f3_inputs','mtr_binding','preconditions','order_gate',
         'packing_gate','registered_scores','wfledger','wfledger.scoring','wfledger.storage',
         'wfledger.history','wfledger.ledger','wfledger.radii','wfledger.packing')
OUTER = ('cl149_gate','cl131','cl131.common','cl131.scoring')


class Missing(Exception):
    pass


def require(ok, reason):
    if not ok:
        raise Missing(reason)


def _member(name):
    return 'wfledger/__init__.py' if name=='wfledger' else name.replace('.','/')+'.py'


def _fixed(first_template, witness_bytes):
    # Runtime provenance of the supplied module must also be verified by the
    # original loader. A digest of a separate byte buffer does not prove a load.
    require(hashlib.sha256(witness_bytes).hexdigest()==WITNESS_SHA, 'witness_source')
    require(hashlib.sha256(first_template).hexdigest()==FIRST_SHA, 'template')
    envelope = json.loads(first_template)
    q = envelope['spec_template']
    require(envelope['step']==q['step']=='01_s06_f3' and q['seed']==20261006 and
            q['mode']=='f3' and q['bundle']==BUNDLE, 'binding')
    worker = envelope['worker_template'].splitlines()
    require([s for s in worker if s.startswith('export ')] ==
            ['export '+' '.join(k+'='+v for k,v in EXPORTS.items())], 'worker_env')
    calls = [s for s in worker if s.startswith('ionice ')]
    require(len(calls)==2 and all(' '+PYTHON+' -B ' in s for s in calls), 'worker_python')
    require(all(_member(n) in q['members'] for n in INNER),'member_scope')
    return q['members']


class LinuxContext:
    @staticmethod
    def compatible():
        return (sys.platform=='linux' and sys.executable==PYTHON and sys.flags.dont_write_bytecode
                and '-B' in sys.orig_argv[1:] and tuple(sys.path[1:4])==ROOTS
                and all(os.environ.get(k)==v for k,v in EXPORTS.items()))

    @staticmethod
    def present(path, directory):
        try:
            if os.path.realpath(path,strict=True)!=path:
                return False
            mode = os.stat(path,follow_symlinks=False).st_mode
            return stat.S_ISDIR(mode) if directory else stat.S_ISREG(mode)
        except (OSError,RuntimeError):
            return False

    @staticmethod
    def clear():
        return not any(name in sys.modules for name in INNER+OUTER)


def runtime_observed(bundle, *, first_template, witness_bytes, witness, context=None):
    """In the original short-lived environment, after trusted loading, call measure once.
    No guessed versions or alternate search root if that package is not deployed.
    """
    require(bundle==BUNDLE,'scope')
    members = _fixed(first_template,witness_bytes)
    ctx = LinuxContext if context is None else context
    require(ctx.compatible(),'interpreter_environment')
    require(ctx.present(BUNDLE,True),'bundle_missing')
    require(all(ctx.present(BUNDLE+'/'+_member(k),False) for k in INNER),'package_incomplete')
    require(ctx.clear(),'business_preloaded')
    try:
        report = witness.measure(bundle)
    except Exception:
        raise Missing('measure_incomplete') from None
    require(ctx.clear(),'business_imported')
    require(set(report)=={'host','versions','python','modules'} and report['host'] and
            report['python']['path']==PYTHON and set(report['versions'])=={'python','numpy','h5py'} and
            all(report['versions'].values()) and
            set(report['modules'])==set(INNER+OUTER+('numpy','h5py')), 'measure_shape')
    for name in INNER:
        module = report['modules'][name]
        rel = _member(name)
        require(module['path']==module['real']==BUNDLE+'/'+rel and
                module['sha256']==members[rel], 'deployed_origin')
    # External module paths and versions must still match an independent reference.
    return report
