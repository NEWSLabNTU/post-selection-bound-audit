"""Build the stable AutoBot-only shell and local administrative receiver."""
import ast
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[3]
ND = 'cl1329_keyan11/aux_29l_site/'
AB = 'cl436_womd_reader_implementation/s12/records/'
DRAW_SHA = 'c4c3ce043e6c2ebabf10fd417507b13d28128461973b08c9fc3f13d3f0cf4f9a'
WOMD_SEED = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed'
DOMAIN = '/home/thsxw/cl1329_b2_01'
ORDER = 'AUX29L-AB01'
ND_REQUEST = '5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5'


def digest(buf):
    return hashlib.sha256(buf).hexdigest()


def bound(path, sha):
    buf = (T5 / path).read_bytes()
    if digest(buf) != sha:
        raise ValueError('source-pin:' + Path(path).name)
    return buf


def checked_replace(buf, old, new):
    if buf.count(old) != 1:
        raise ValueError('substitution')
    return buf.replace(old, new)


def binding_selector(source):
    text = source.decode()
    names = {'TOKEN', 'SEP', 'END', 'nonspace', 'string_end', 'skip', 'limits', 'structure', 'pick'}
    nodes = []
    for node in ast.parse(text).body:
        name = getattr(node, 'name', None)
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            name = getattr(node.targets[0], 'id', None)
        if name in names:
            nodes.append(ast.get_source_segment(text, node))
            names.remove(name)
    if names:
        raise ValueError('selector-members')
    return ('import json,re\nfrom cell_k import need\n\n' + '\n\n'.join(nodes) + '\n').encode()


def pack():
    job = bound('cl1329_keyan11/four_tables_28g/job_g_wf.py',
                '7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c')
    if ('AB_ROOT = ' + repr(WOMD_SEED)).encode() not in job:
        raise ValueError('original-root')
    request = bound('cl1329_keyan11/aux_29l/request_ab29l.py',
                    '194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597')
    groups = {}
    for node in ast.parse(request).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            if node.targets[0].id in {'CORE', 'OPTION'}:
                groups.update(ast.literal_eval(node.value))
    if tuple(groups) != ('aux_i.py','aux_i_key.py','cells_j.py','reuse_j.py','cell_k.py',
                         'one_pass_k.py','entry29l.py','ratio29.py','adapter29l.py'):
        raise ValueError('common-load-order')
    modules = [(name[:-3], bound(path, sha)) for name, (path, sha) in groups.items()]
    nd_source = bound(ND + 'site_nd_v2.py',
                      '2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0')
    modules += [
        ('request_ab29l', request),
        ('old_draw', bound(ND + 'old_draw.py',
                           '019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f')),
        ('axis_nd', bound(ND + 'axis_nd.py',
                          '3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4')),
        ('receipt_projection', binding_selector(nd_source)),
        ('autobot_projection_29l', bound(AB + 'aux_29l/autobot_projection_29l.py',
                                         '2f72545e64663eeb69f93cd0dd532649835b7266d2ccf6fa6cc3416862384853')),
        ('bridge_ab29l', bound(AB + 'aux_29l/remaining/bridge_ab29l.py',
                              'd2fc05134905bbe498e3085dd8f3040d41c380be3956012a76ad52935d500367')),
        ('site_ab', bound(AB + 'aux_29l_envelope/site_ab.py',
                          '22e603e4e037ad7ee98e054d83aaa9bd96abce74a4f86d695a3da1e8cd006f50')),
    ]
    pins = [(name, code, digest(code)) for name, code in modules]
    locations = (WOMD_SEED, DOMAIN + '/item28g01/receipt.json',
                 DOMAIN + '/AUX29L-ND01/receipt.json', DOMAIN + '/' + ORDER)
    worker = ('modules=' + ascii(pins) + '\nlocations=' + repr(locations) + '\n'
              + 'expected_draw=' + repr(DRAW_SHA) + '\n').encode() + b"""import sys,hashlib,types
def load():
    loaded={}
    for name,buf,pin in modules:
        if name in sys.modules or hashlib.sha256(buf).hexdigest()!=pin:
            raise RuntimeError('code')
        mod=types.ModuleType(name)
        mod.__file__=name+'.py'
        sys.modules[name]=mod
        exec(compile(buf,mod.__file__,'exec'),mod.__dict__)
        loaded[mod.__file__]=buf
    return mod,loaded
if __name__=='__main__':
    try:
        site,members=load()
        if site.execute(*locations,members,expected_draw)!='STORED':
            raise RuntimeError('state')
        print('STORED',flush=True)
    except BaseException:
        print('HOLD',flush=True)
        raise SystemExit(2)
"""
    shell = bound(ND + 'request_nd_v2.sh', ND_REQUEST)
    head, rest = shell.split(b"<<'END_29L_ND'\n")
    old_worker, tail = rest.split(b'END_29L_ND\n')
    head = checked_replace(head, b'nvidia-smi --help >/dev/null\n',
                           b'nvidia-smi --help >/dev/null 2>&1 || exit $?\nexec 2>/dev/null\n')
    tail = checked_replace(tail, digest(old_worker).encode(), digest(worker).encode())
    tail = checked_replace(tail, b"echo 'AUX29L-ND01 HOLD'; ", b'')
    tail = checked_replace(tail, b"  echo 'AUX29L-ND01 HOLD'\n", b'')
    candidate = (head + b"<<'END_29L_AB'\n" + worker + b'END_29L_AB\n' + tail)
    # Only replace the inherited shell order, leaving the ND axis path in worker untouched.
    first, last = candidate.split(worker)
    shell = first.replace(b'AUX29L-ND01', ORDER.encode()) + worker + last.replace(b'AUX29L-ND01', ORDER.encode())
    receiver = bound(ND + 'receive_nd_v2.py',
                     'e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66')
    receiver = checked_replace(receiver, ND_REQUEST.encode(), digest(shell).encode())
    receiver = checked_replace(receiver, b'D.parents[1]', b'D.parents[3]')
    receiver = checked_replace(receiver, b'request_nd_v2.sh', b'request_ab_once.sh')
    receiver = checked_replace(receiver, b'admin_nd_site.json', b'admin_ab_site.json')
    receiver = checked_replace(receiver, b'claimed_nd_site.json', b'claimed_ab_site.json')
    receiver = checked_replace(receiver, b",result['n'],result['end']", b'')
    receiver = receiver.replace(b'AUX29L-ND01', ORDER.encode()).replace(b'29L NDPNet', b'29L AutoBot')
    ast.parse(worker)
    ast.parse(receiver)
    manifest = {
        'order': ORDER, 'draw_sha256': DRAW_SHA, 'worker_sha256': digest(worker),
        'request_sha256': digest(shell), 'receiver_sha256': digest(receiver),
        'members': {name + '.py': sha for name, _, sha in pins},
    }
    return worker, shell, receiver, manifest


if __name__ == '__main__':
    worker, shell, receiver, manifest = pack()
    artifacts = {'worker_ab.py': worker, 'request_ab_once.sh': shell, 'receive_ab_once.py': receiver,
                 'PACKAGE_AB.json': json.dumps(manifest, sort_keys=True, indent=2).encode() + b'\n'}
    for name, buf in artifacts.items():
        with (HERE / name).open('xb') as fd:
            if fd.write(buf) != len(buf):
                raise OSError('short-write')
        if (HERE / name).read_bytes() != buf:
            raise OSError('readback')
        print(name, digest(buf))
