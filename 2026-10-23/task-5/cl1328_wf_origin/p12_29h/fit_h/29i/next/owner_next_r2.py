"""P12 WF only. No options, deployment, authentication service, signing or data output.
The original owner must already confine the new interpreter and authenticate the live inputs.
Run the worker and supervisor in different processes. Never pass a self-declared release.
"""
import hashlib
import importlib
import os
from pathlib import Path
import sys

PROGRAMS = {
 "cl1329_keyan11/primary_29a/p12_29h/intake_h.py": "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf",
 "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py": "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae",
 "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py": "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c",
 "cl1329_keyan11/primary_29a/p12_29h/meter_h.py": "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce",
 "cl1329_keyan11/primary_29a/p12_29h/paired_h.py": "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b",
 "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py": "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4",
 "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/sample28c.py": "19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365",
 "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py": "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca",
 "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py": "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa",
 "cl1329_keyan11/primary_29a/p12_bridge.py": "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d",
 "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py": "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83",
 "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py": "86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a",
 "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/weights_i.py": "08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906",
 "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py": "91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949",
 "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py": "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc",
 "cl1329_keyan11/primary_29a/shared/shared_target.py": "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361",
 "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py": "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71",
 "cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py": "6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d",
 "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py": "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b",
 "cl1328_wf_origin/p12_29h/fit_h/kernels.py": "2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9",
 "cl1328_wf_origin/p12_29h/fit_h/prepare_h.py": "bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75",
 "cl1328_wf_origin/p12_29h/fit_h/choose_h.py": "e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28",
 "cl1328_wf_origin/p12_29h/wf29h.py": "9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f",
 "cl1328_wf_origin/p12_29h/wire29h.py": "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d",
 "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py": "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6",
 "cl1328_wf_origin/p12_29h/fit_h/29i/origins_i.py": "1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392",
 "cl1328_wf_origin/p12_29h/fit_h/29i/entry_i.py": "fc506736fd66021cbd60ff1888b44af6102542cb020205cf03d0d05449666ea0",
 "cl1328_wf_origin/p12_29h/fit_h/29i/port_i.py": "327040f12837c77ba4f56154c6d0945e01831bc08646522fe49332e8e27ed98c"
}
ROOT = Path(__file__).resolve().parent.parents[4]
COUNT = ('AB','none','A','B')
THREADS = ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS')
PREFIX = 'p12_29h.fit_h.29i.'
SECTIONS = ('total','read','project-and-draw') + tuple(
    w+'/'+phase for w in COUNT for phase in ('generate','fit-combine','fixed','profile'))


def require(test, message):
    if not test:
        raise ValueError(message)


# Each value must be supplied independently by the original origin authority. The tuple
# order is exactly the order consumed by entry_i.Keeper. Do not construct values from ROUTE.
FIELDS = {
    'stage': ('stage','build'),
    'excluded': ('excluded','build'),
    'configuration': ('F','manifest'),
    'history-index': ('cache','history','storage'),
    'history': ('cache','history','storage'),
    'ledger-header': ('F','cache','ledger','storage','adapter'),
    'ledger-index': ('F','cache','ledger','storage','adapter'),
    'trajectory': ('F','cache','ledger','storage','adapter'),
}


def from_authority(current, cleared):
    """Pack already verified origin evidence, after independent authentication.
    The caller owns current and eight whole-file claims. A missing claim stays missing.
    No fallback to current digests, installed files, selected fields or raw input inspection.
    """
    require(type(current) is dict and set(current)==set('scope pid executable lock manifest build'.split()),
            'WF_NO_CURRENT')
    require(type(cleared) is dict and set(cleared)==set(FIELDS),'WF_MISSING_ROLE')
    slots={}
    for role,names in FIELDS.items():
        row=cleared[role]
        require(type(row) is dict and set(row)==set(names)
                and all(type(row[n]) is str and row[n] for n in names),'WF_SOURCE_EVIDENCE')
        slots[role]=tuple(row[n] for n in names)
    return dict(current,complete_no_label=slots)


def software():
    """Read only the explicitly named program files, before the worker can obtain any grant."""
    paths = {}
    for key,h in PROGRAMS.items():
        p = ROOT/key
        require(p.resolve(strict=True) == p and hashlib.sha256(p.read_bytes()).hexdigest() == h,
                'WF_CODE_SOURCE')
        require(p.stem not in paths, 'WF_DUPLICATE_SOURCE')
        paths[p.stem] = p
    return paths


def origins(paths):
    for name,mod in tuple(sys.modules.items()):
        base=name.rsplit('.',1)[-1]
        if base in paths and ('.' not in name or name.startswith('p12_29h.')):
            require(mod is not None and Path(mod.__file__).resolve()==paths[base], 'WF_ORIGIN')


def load():
    paths = software()
    origins(paths)
    # Keep the original roots, including the measured_next origin check.
    sys.path[:0] = [str(paths['measured_next'].parent), str(ROOT/'cl1328_wf_origin')]
    m = importlib.import_module('measured_next')
    c = importlib.import_module(PREFIX+'custody_i')
    e = importlib.import_module(PREFIX+'entry_i')
    origins(paths)
    require(c.wf is m.w.wf_modules()[0] and c is e.c and e.w is c.w, 'WF_IDENTITY')
    require(tuple(w for w,_ in m.w.ORDER)==COUNT, 'WF_ORDER')
    return m,c,e.Keeper


def _audit(event, args):
    # Extra write/egress tripwire. Not a replacement for the original OS read and output restrictions.
    if event=='open':
        flags=args[2]
        require(type(flags) is int and not flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|
                                                   os.O_TRUNC|os.O_APPEND), 'WF_WRITE')
    elif event in ('socket.connect','socket.bind','socket.sendto','socket.sendmsg','socket.getaddrinfo',
                   'subprocess.Popen','os.fork','os.exec','os.posix_spawn','os.system','os.chdir',
                   'os.remove','os.rename','os.mkdir','os.rmdir','os.truncate','os.chmod','os.chown',
                   'os.symlink','os.link','os.kill','os.putenv','os.unsetenv'):
        raise PermissionError('WF_NO_EGRESS')


def _context():
    require(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize
            and sys.platform=='linux' and os.environ.get('CUDA_VISIBLE_DEVICES')==''
            and all(os.environ.get(k)=='1' for k in THREADS), 'WF_ISOLATED')


class Worker:
    """A single caller-owned isolated process. take_verified() is the original consuming
    authority, bound to this process, code, data scope, isolation and supervisor channel.
    It supplies independently cleared full object chains, not selected field checks.
    """
    def __init__(self, take_verified):
        self._take=take_verified

    def run(self, report):
        take,self._take=self._take,None
        require(callable(take) and type(report) is dict and not report, 'WF_FRESH')
        _context()
        m,c,Keeper=load()
        pid,exe=c.process()
        sys.addaudithook(_audit)
        def consume():
            nonlocal take
            fn,take=take,None
            _context()
            require(callable(fn) and c.process()==(pid,exe), 'WF_OWNER')
            handoff=fn()
            # Do not fill identity fields from local code, paths or data.
            # Snapshot only what the independently authenticated source actually returned.
            require(type(handoff) is dict and type(handoff.get('complete_no_label')) is dict,
                    'WF_UNPROVED')
            decision=handoff.copy()
            decision['complete_no_label']=handoff['complete_no_label'].copy()
            _context()
            require(c.process()==(pid,exe), 'WF_OWNER')
            return decision
        keeper=Keeper(consume)
        # The only measured entry. Never call Inputs.run, host.four, port_i.fit or a second reader.
        return m.wayformer(c.Origin(keeper),report)


class Supervisor:
    """The owner supplies its actual child (no undrained stdio pipes) and its dedicated
    administrative receiver. It authenticates that exact child and retains failure receipts.
    No worker result, command, name lookup, timeout, return-code argument or automatic retry.
    """
    def __init__(self, child, take_report):
        import subprocess
        require(isinstance(child,subprocess.Popen) and type(child.pid) is int and child.pid>0
                and child.stdout is None and child.stderr is None and callable(take_report),
                'WF_CHILD')
        self._pending=(child, take_report, child.pid)
        self.returncode=None
        self.report=None

    def finish(self):
        task,self._pending=self._pending,None
        require(task is not None,'WF_WAIT_USED')
        child,receive,pid=task
        try:
            # Drain the original single-report channel even when the worker cannot finish.
            self.report=receive(pid)
        finally:
            self.returncode=child.wait()
        require(child.pid==pid and type(self.returncode) is int and child.returncode==self.returncode,
                'WF_WAIT')
        r=self.report
        require(type(r) is dict and r.get('terminal')=='pending-external-exit', 'WF_REPORT')
        require(set(r)<=set('completed terminal failure_class stages period_s seen_processes resource_error '
                            'root_lifetime_peak_wset_bytes coverage failed_stages sample_misses unmeasured'.split())
                and type(r.get('stages')) is dict and set(r['stages'])<=set(SECTIONS)
                and all(type(row) is dict and set(row)<=set('start end seconds tree_peak_rss_bytes samples '
                       'max_processes misses largest_step_s status'.split())
                        for row in r['stages'].values()), 'WF_ADMIN')
        # The real exit is already retained even if there is no usable report.
        m,_,_=load()
        merged=m.after_wait(r,self.returncode)
        if merged['terminal']=='ok':
            require(set(r['stages'])==set(SECTIONS) and all(
                row['status']=='ok' and row['samples']>0 and row['misses']==0 and
                row['seconds'] is not None and row['tree_peak_rss_bytes'] is not None
                for row in r['stages'].values()), 'WF_METER')
        return merged
