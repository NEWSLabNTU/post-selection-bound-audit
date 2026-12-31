BLOCK = b'"""Embed in the original authenticated main file. No standalone dispatch or input discovery."""\nimport hashlib\nimport json\nimport sys\nimport types\n\n\ndef _p09i(main,*,role,approved_receipt_sha,receipt,software,route_bytes,image,live,\n          protected,reads,spools,own):\n    def need(ok):\n        if not ok:\n            raise ValueError(\'30I admission\')\n    def digest(data):\n        need(type(data) is bytes)\n        return hashlib.sha256(data).hexdigest()\n    def check_id(pair):\n        need(type(pair) is list and len(pair)==2 and pair[0]==2065 and\n             all(type(v) is int and v>0 for v in pair))\n        return tuple(pair)\n    pins={\'parent30h_l.py\':\'9f7ef2f266922fbf747468a231a24527cc9c1356cbe716e44c2023932a01fa7f\',\n          \'host30h_l.py\':\'47b8bb5e1674feea26ad07ba928ea4b8f878374f3f3ca504414b72bd14d2301b\',\n          \'cl812_limits30h.py\':\'86ff0711124098211e895adf9506a4e1e617ed72d448efa5b8eba9927608d066\'}\n    need((main,role) in ((\'__main__\',\'parent\'),(\'__mp_main__\',\'child\'),\n                         (\'__main__\',\'source\'),(\'__main__\',\'holder\')))\n    need(digest(receipt)==approved_receipt_sha and digest(route_bytes)==\'2a05c944306145ad58e15f182d137ea635dec6174b9d4f0606a5d5982e81c70f\')\n    obj=json.loads(receipt)\n    need(type(software) is dict and set(software)==set(pins)==set(obj[\'files\']))\n    need({k:digest(v) for k,v in software.items()}==pins)\n    ids=[check_id(x) for x in (obj[\'identity\'],*obj[\'files\'].values())]\n    need(len(set(ids+[(2065,36449651),(2065,36449652),(2065,36449674)]))==7)\n    want=dict(kind=\'CL812_LIMITS_ONLY\',root=[2065,36449651],code=[2065,36449652],\n              oversight=[2065,36449674],uid=1000090,identity=obj[\'identity\'],files=obj[\'files\'],\n              path=\'/home/thsxw/wf_cg_dev_29o_a02/limits06_30i\',\n              loader=\'1b9091d5b566286c8095bddbb2f37497e5614b4d4fee53e0f17682b42294bc44\',pins={k:[len(v),pins[k]] for k,v in software.items()})\n    need(receipt==(json.dumps(want,sort_keys=True,separators=(\',\',\':\'))+\'\\n\').encode(\'ascii\'))\n    args=dict(own)\n    keys={\'parent\':{\'supply\'},\'child\':{\'supply\'},\'source\':{\'batch\',\'custody\',\'witness\',\'lease\'},\n          \'holder\':{\'control\',\'lease\'}}\n    need(set(args)==keys[role])\n    if role in (\'parent\',\'child\'):\n        args.update(host_bytes=software[\'host30h_l.py\'],parent_bytes=software[\'parent30h_l.py\'])\n    key=\'cl812_limits30h\'\n    need(key not in sys.modules)\n    limits=types.ModuleType(key)\n    sys.modules[key]=limits\n    exec(compile(software[\'cl812_limits30h.py\'], \'cl812_limits30h.py\',\'exec\',dont_inherit=True),\n         vars(limits))\n    result=limits.run06(main,role=role,protected=protected,reads=reads,spools=spools,\n                        route_bytes=route_bytes,image=image,live=live,**args)\n    if role==\'parent\':\n        need(result==dict(seed=20261006,status=\'ACCOUNTED\'))\n    if role==\'child\':\n        need(result is None)\n    return result\n\n\ntry:\n    p09i_result=_p09i(__name__,**p09i_context)\nexcept BaseException:\n    raise SystemExit(1) from None\n'
ROUTE = b'"""P09 CG(F0) host-side calling code for the existing trusted file.\n\nNo action on import. The admitting authority supplies one measured image per\nfresh interpreter, the authenticated local role and its own live providers.\nNo paths, credentials, delegation, transport or permission are created here.\nDo not place this file in either installed software tree.\n"""\nfrom hashlib import sha256\nimport json\nimport sys\nfrom types import ModuleType\n\nRELEASE = \'f2166f51f91ee23c05e6db5bc99b48178429d5eadd35de3f33f98cbcc148e710\'\n\n\ndef _host(image):\n    # The existing owner measured this nine-file image against DELTA06.\n    # The pinned entry checks the remaining eight before using any of them.\n    software = image.copy()\n    entry = software.pop(\'release06.py\')\n    if type(entry) is not bytes or sha256(entry).hexdigest() != RELEASE:\n        raise ValueError(\'host release\')\n    api = ModuleType(\'release06\')\n    exec(compile(entry, \'release06.py\', \'exec\', dont_inherit=True), vars(api))\n    return api, software\n\n\ndef _local_plan(approved):\n    """After graph activation only. Decode an independently admitted canonical\n    document with the installed types. Never calculate or fill ticket fields.\n    An existing local Plan must pass the identical installed validator.\n    """\n    transfer = sys.modules[\'transfer_o\']\n    if type(approved) is not bytes:\n        transfer.plan_bytes(approved)\n        return approved\n    sup = transfer.sup\n    fields = json.loads(approved)\n    fields[\'tickets\'] = tuple(sup.Ticket(**t) for t in fields[\'tickets\'])\n    for field in (\'admin\', \'private\'):\n        fields[field] = sup.Root(**fields[field])\n    plan = sup.Plan(**fields)\n    if transfer.plan_bytes(plan) != approved:\n        raise ValueError(\'canonical approved plan\')\n    return plan\n\n\ndef source06(*, image, live, batch, custody, witness, lease):\n    """Source owner only. Return two local calls, with no implicit preparation.\n    Keep the original process and its Batch alive. No second acceptance path.\n    """\n    api, software = _host(image)\n    prepare, accept, deliver = api.source(\n        software=software, live=live, batch=batch, custody=custody,\n        witness=witness, lease=lease)\n\n    def commit(approved, reviewed):\n        # reviewed comes only from the independent junction_o.review result.\n        # Failure is final, including a malformed handoff before Batch.accept.\n        nonlocal accept\n        once, accept = accept, None\n        plan = _local_plan(approved)\n        if type(reviewed) is not bytes or sys.modules[\'transfer_o\'].plan_bytes(plan) != reviewed:\n            raise ValueError(\'independent review\')\n        if once is None or once(plan) is not True:\n            raise ValueError(\'source acceptance\')\n        return deliver  # Installed 06-only callable, still inside the source.\n\n    return prepare, commit\n\n\ndef holder06(*, image, live, control, lease):\n    """Only the holder exposes admit, acquire, groups on its existing channel."""\n    api, software = _host(image)\n    return api.holder(software=software, live=live, control=control, lease=lease)\n\n\ndef supervisor06(main_name, *, role, image, live, supply):\n    """Top level of the original protected file in both authenticated roles.\n    No child provider call until the installed loader is invoked by _boot.\n    """\n    api, software = _host(image)\n\n    def current(seed):\n        fields = dict(supply(seed))\n        fields[\'plan\'] = _local_plan(fields[\'plan\'])\n        return fields\n\n    return api.supervisor(main_name, role=role, software=software, live=live,\n                          supply=current)\n'
RECEIPT = None
BODY = b'"""CL812 trusted top-level body. No standalone account or ticket creation."""\nimport hashlib\nimport json\nimport os\nimport sys\nfrom threading import Lock\n\nSEED = 20261006\nEXE = \'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python\'\nRECEIPT_SHA = None\nBLOCK_SHA = \'e0ad6ba22ba2087e6e0a7cf9966c1756291dcf0cdded29d843c3541fdb57f3fe\'\nROUTE_SHA = \'2a05c944306145ad58e15f182d137ea635dec6174b9d4f0606a5d5982e81c70f\'\nHOST_LIVE = \'590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d\'\nHOLDER = \'ba44df2760003ef02adeeffa60a8c73a5eb25ef170d9ad089ee4450adc5f46b2\'\nPEER = \'b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632\'\n\n\ndef need(ok):\n    if not ok:\n        raise RuntimeError(\'30I held\')\n\n\ndef sha(x):\n    need(type(x) is bytes)\n    return hashlib.sha256(x).hexdigest()\n\n\ndef fields(mapping, names):\n    need(type(mapping) is dict and set(mapping) == set(names.split()))\n    return mapping.copy()\n\n\ndef require_api(obj, names):\n    for key in names.split():\n        need(callable(getattr(obj, key)))\n\n\ndef parent_inputs(data):\n    # The authenticated manager retains the original control and witness independently.\n    values = fields(data, \'plan prepared prior accepted control observer child_ids watch archive lifetime grace max_bytes review_delivery\')\n    forward = values.pop(\'review_delivery\')\n    need(type(values[\'plan\']) is bytes and values[\'control\'] is not values[\'observer\'])\n    need(json.loads(values[\'plan\'])[\'profile\'] == \'BOUND_DEV\')\n    require_api(values[\'control\'], \'read active reserve commit\')\n    require_api(values[\'observer\'], \'read\')\n    need(callable(values[\'accepted\']))\n    # None denotes prior acceptance. The original witness is still read exactly once\n    # by supervise06, and the original _checked runs even in the prior-acceptance case.\n    if forward is not None:\n        need(callable(forward))\n        reviewed = sys.modules[\'cl812_host30h_l\'].review06(\n            ROUTE, values[\'plan\'], values[\'prepared\'], values[\'prior\'])\n        need(type(reviewed) is bytes and reviewed == values[\'plan\'])\n        need(forward(reviewed) is None)\n    return values\n\n\ndef child_inputs(data):\n    values = fields(data, \'plan parent_ids lifetime binding_bytes proof provider witness take journal authority receive_seconds\')\n    need(type(values[\'plan\']) is bytes and type(values[\'binding_bytes\']) is bytes)\n    plan = json.loads(values[\'plan\'])\n    first = plan[\'tickets\'][0]\n    need(plan[\'profile\'] == \'BOUND_DEV\' and first[\'seed\'] == SEED and\n         sha(values[\'binding_bytes\']) == first[\'expected_sha256\'])\n    need(callable(values[\'take\']) and values[\'provider\'] is not values[\'witness\'])\n    require_api(values[\'provider\'], \'admit acquire groups\')\n    require_api(values[\'witness\'], \'reserved delivered paired\')\n    require_api(values[\'authority\'], \'confirm projection\')\n    require_api(values[\'journal\'], \'admission same_store whole_file mapping same_reader key begin same_pair complete closed end journal\')\n    return values\n\n\ndef enter(role, material, open_events):\n    need(sha(RECEIPT) == RECEIPT_SHA and sha(BLOCK) == BLOCK_SHA and sha(ROUTE) == ROUTE_SHA)\n    context = fields(material, \'software image live protected reads spools\')\n    live = fields(context[\'live\'], \'runtime installation peer_receipt identities approved actual index files independent\')\n    need(sha(live[\'files\'][\'live_q2.py\']) == HOST_LIVE and\n         sha(live[\'files\'][\'holder_o.py\']) == HOLDER and\n         sha(live[\'independent\'][1][\'live_q2.py\']) == PEER)\n    context[\'live\'] = live\n    pid, parent = os.getpid(), os.getppid()\n    need(callable(open_events) and (role == \'parent\' or parent > 1))\n    once, origin, take = Lock(), Lock(), Lock()\n    events = None\n\n    def loaded(raw):\n        nonlocal events\n        need(once.acquire(False) and type(raw) is bytes)\n        state = sys.modules[\'cl812_limits30h\']._STATE\n        need(state == (pid, role, context[\'protected\']) and os.getpid() == pid)\n        record = json.loads(raw)\n        need((record[\'role\'], record[\'pid\'], record[\'runtime\']) == (role, pid, live[\'runtime\']))\n        # No provider, admission, opening or worker endpoints before the guard.\n        events = fields(open_events(pid, parent, SEED), \'attest_loaded attest_origins inputs\')\n        need(all(callable(f) for f in events.values()))\n        return events[\'attest_loaded\'](raw)\n\n    def origins(raw):\n        need(events is not None and origin.acquire(False) and os.getpid() == pid)\n        return events[\'attest_origins\'](raw)\n\n    def supply(seed):\n        need(type(seed) is int and seed == SEED and take.acquire(False) and\n             origin.locked() and os.getpid() == pid and os.getppid() == parent)\n        data = events[\'inputs\'](seed)\n        return parent_inputs(data) if role == \'parent\' else child_inputs(data)\n\n    live.update(attest_loaded=loaded, attest_origins=origins)\n    context.update(own=dict(supply=supply), role=role, receipt=RECEIPT,\n                   approved_receipt_sha=RECEIPT_SHA, route_bytes=ROUTE)\n    env = dict(__name__=__name__, p09i_context=context)\n    exec(compile(BLOCK, \'activation.py\', \'exec\', dont_inherit=True), env)\n    return env[\'p09i_result\']\n\n\ndef start():\n    need(sys.platform == \'linux\' and sys.executable == EXE and\n         sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site and\n         sys.flags.utf8_mode and not sys.flags.optimize)\n    need(not {\'numpy\', \'h5py\', \'cl812_limits30h\', \'cl812_host30h_l\'}.intersection(sys.modules))\n    if __name__ == \'__main__\':\n        material, events = globals().pop(\'_cl812_parent\')\n        result = enter(\'parent\', material, events)\n        need(result == dict(seed=SEED, status=\'ACCOUNTED\'))\n        return result\n    need(__name__ == \'__mp_main__\' and \'_cl812_parent\' not in globals())\n    # Only the measured child-local software/policy handoff and real event opener.\n    # Reached by SpawnProcess before target lookup. No inherited parent environment.\n    space = {\'__name__\': \'cl812_worker_origin\'}\n    exec(compile(WORKER, \'worker_origin.py\', \'exec\', dont_inherit=True), space)\n    material, events = space[\'child_surface\'](os.getpid(), os.getppid(), SEED)\n    need(enter(\'child\', material, events) is None)\n    return None\n\n\ntry:\n    _cl812_result = start()\nexcept BaseException:\n    raise SystemExit(1) from None\n'
"""Run only in the independent, already admitted manager, before any work.
The application owner supplies the immutable file and a separately approved
worker event adapter. Never load a path or code supplied by a worker.
"""
import ast
import hashlib
import os
from pathlib import Path
import runpy
import stat
import sys
from threading import Lock

_USED = Lock()
_EXE = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
_BODY = '8ee66050435e0d85dd33a2256a40561b12483aff7ed74d9a92721b0a74e172a7'


def require(ok):
    if not ok:
        raise ValueError('CL812 admission')


def pin(raw, approved):
    require(type(raw) is bytes and raw and type(approved) is str and
            hashlib.sha256(raw).hexdigest() == approved)


def render(*, worker, worker_sha):
    """Only approved ordinary worker client source. No ticket, plan or runtime secret."""
    pin(worker, worker_sha)
    pin(BODY, _BODY)
    node, = ast.parse(worker).body
    require(type(node) is ast.FunctionDef and node.name == 'child_surface'
            and not node.decorator_list and not node.args.defaults
            and not node.args.kwonlyargs and not node.args.posonlyargs
            and not node.args.kwarg and not node.args.vararg and node.returns is None
            and len(node.args.args) == 3 and not any(a.annotation for a in node.args.args))
    compile(worker, 'worker_origin.py', 'exec', dont_inherit=True)
    main = b''.join(k.encode('ascii') + b' = ' + repr(raw).encode('ascii') + b'\n'
                    for k, raw in [('BLOCK', BLOCK), ('ROUTE', ROUTE), ('RECEIPT', RECEIPT),
                                   ('WORKER', worker)]) + BODY
    compile(main, 'cg06_main.py', 'exec', dont_inherit=True)
    return main


def _stable(path, approved_id, expected):
    require(type(path) is str and path.endswith('.py') and Path(path).is_absolute()
            and str(Path(path).resolve(strict=True)) == path and
            type(approved_id) is tuple and len(approved_id) == 2 and
            all(type(i) is int and i > 0 for i in approved_id))
    def identity(st):
        require(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and
                not st.st_mode & 0o022 and st.st_size == len(expected)
                and (st.st_dev, st.st_ino) == approved_id)
        return st.st_uid, st.st_mode, st.st_mtime_ns, st.st_ctime_ns
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW |
                           os.O_NONBLOCK), 'rb') as f:
        before = identity(os.fstat(f.fileno()))
        require(f.read(len(expected)+1) == expected)
        require(before == identity(os.fstat(f.fileno())) == identity(os.lstat(path)))
        return before


def dispatch(*, path, identity, main_sha, worker, worker_sha, material, open_events):
    """Once, in the real protected manager. No CLI, login, permissions or subprocess here.
    The independent outer custodian guarantees immutable ancestry and file contents
    across run_path and spawn. Its external loss monitor must cover this whole call.
    """
    try:
        require(_USED.acquire(False) and sys.platform == 'linux' and sys.executable == _EXE
                and sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site
                and sys.flags.utf8_mode and not sys.flags.optimize and len(sys.argv) == 1
                and not {'numpy','h5py','cl812_limits30h','cl812_host30h_l'}.intersection(sys.modules))
        main = render(worker=worker, worker_sha=worker_sha)
        pin(main, main_sha)
        stamp = _stable(path, identity, main)
        result = runpy.run_path(path, run_name='__main__',
                                init_globals={'_cl812_parent': (material, open_events)})
        require(result['_cl812_result'] == dict(seed=20261006, status='ACCOUNTED'))
        require(stamp == _stable(path, identity, main))
        return result['_cl812_result']
    except BaseException:
        raise SystemExit(1) from None
