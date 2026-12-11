"""Local test of remote_stage_b2.py (B-2 pre-written verdict).  Fixture vehicle_parameters.py = a header that defines
or imports BoxParameters (one per case) + the server's own VehicleParameters class and get_pacifica_parameters text
as registered by the stage B SSH (stage_b/evidence/stdout.jsonl).  In-process: every case through analyse();
end-to-end in WSL Ubuntu 22.04 (python3 -B -I -S -, like the server): four cases, exit code and "nothing written"."""
import base64
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE.parent
REMOTE = (HERE / 'remote_stage_b2.py').read_text(encoding='utf-8')
REL = 'nuplan/common/actor_state/vehicle_parameters.py'
WSL = ['wsl.exe', '-d', 'Ubuntu-22.04', '--']

rows = [json.loads(l) for l in (V4 / 'stage_b/evidence/stdout.jsonl').read_text(encoding='utf-8').splitlines()]
DEFS = next(r for r in rows if r['kind'] == 'devkit_five_places')['files']['vehicle_parameters']['definitions']
SERVER_CLASS = DEFS['VehicleParameters.<class>']['source']
SERVER_PACIFICA = DEFS['<module>.get_pacifica_parameters']['source']
assert SERVER_CLASS.startswith('class VehicleParameters(BoxParameters):') and 'super().__init__' not in SERVER_CLASS

IMPORTS = 'from __future__ import annotations\n\nfrom abc import ABC\nfrom typing import Any, Optional, Tuple, Type\n'


def box(half='return self.length / 2.0', extra='', bases='ABC', deco='', half_deco='    @property\n', length_prop=''):
    return ('%sclass BoxParameters(%s):\n    """Box."""\n\n    width: float\n    length: float\n    height: Optional[float]\n%s%s\n'
            '    @property\n    def half_width(self) -> float:\n        """\n        :return: [m] half width\n        """\n'
            '        return self.width / 2.0\n\n%s    def half_length(self) -> float:\n        """\n        :return: [m] half length\n'
            '        """\n        %s\n' % (deco, bases, extra, length_prop, half_deco, half))


def vp(header):
    return header + '\n\n' + SERVER_CLASS + '\n\n\n' + SERVER_PACIFICA + '\n'


SAME = IMPORTS + '\n\n' + box()
CASES = {
    # name: ({rel: text}, expected verdict, expected half_length source or None)
    'same_file_property_length_div_2_0': ({REL: vp(SAME)}, 'PASS', 'property'),
    'form_length_div_2_int': ({REL: vp(IMPORTS + box(half='return self.length / 2'))}, 'PASS', 'property'),
    'form_length_mul_0_5': ({REL: vp(IMPORTS + box(half='return self.length * 0.5'))}, 'PASS', 'property'),
    'form_0_5_mul_length': ({REL: vp(IMPORTS + box(half='return 0.5 * self.length'))}, 'PASS', 'property'),
    'absolute_import_other_module': ({REL: vp(IMPORTS + 'from nuplan.common.actor_state.box_parameters import BoxParameters\n'),
                                      'nuplan/common/actor_state/box_parameters.py': SAME}, 'PASS', 'property'),
    'relative_import': ({REL: vp(IMPORTS + 'from .box_parameters import BoxParameters\n'),
                         'nuplan/common/actor_state/box_parameters.py': SAME}, 'PASS', 'property'),
    'package_reexport_chain': ({REL: vp(IMPORTS + 'from nuplan.common.geometry import BoxParameters\n'),
                                'nuplan/common/geometry/__init__.py': 'from nuplan.common.geometry.box import BoxParameters\n',
                                'nuplan/common/geometry/box.py': SAME}, 'PASS', 'property'),
    'module_attribute_base': ({REL: vp(IMPORTS + 'import nuplan.common.actor_state.box_parameters as bp\n').replace(
                                   'class VehicleParameters(BoxParameters):', 'class VehicleParameters(bp.BoxParameters):'),
                               'nuplan/common/actor_state/box_parameters.py': SAME}, 'PASS', 'property'),
    'imported_file_over_20kb': ({REL: vp(IMPORTS + 'from nuplan.common.actor_state.box_parameters import BoxParameters\n'),
                                 'nuplan/common/actor_state/box_parameters.py': SAME + '\n' + '# padding\n' * 2500}, 'PASS', 'property'),
    'two_level_mro_mixin': ({REL: vp(IMPORTS + '\n\nclass HalfLengthMixin:\n    @property\n    def half_length(self) -> float:\n'
                                     '        return self.length / 2.0\n\n\nclass BoxParameters(HalfLengthMixin, ABC):\n'
                                     '    length: float\n')}, 'PASS', 'property'),
    'dataclass_decorated_base': ({REL: vp(IMPORTS + 'from dataclasses import dataclass\n\n\n' + box(deco='@dataclass\n'))}, 'PASS', 'property'),
    'only_in_unexecuted_base_init': ({REL: vp(IMPORTS + '\n\nclass BoxParameters(ABC):\n    def __init__(self, length: float):\n'
                                               '        self.length = length\n        self.half_length = self.length / 2\n')},
                                     'RUNTIME_UNREACHABLE', 'runtime_unreachable'),
    'wrong_form_div_3': ({REL: vp(IMPORTS + box(half='return self.length / 3.0'))}, 'MISMATCH', 'property'),
    'property_with_extra_statement': ({REL: vp(IMPORTS + box(half='h = self.length\n        return h / 2.0'))}, 'MISMATCH', 'property'),
    'half_of_width_not_length': ({REL: vp(IMPORTS + box(half='return self.width / 2.0'))}, 'MISMATCH', 'property'),
    'plain_method_not_property': ({REL: vp(IMPORTS + box(half_deco=''))}, 'MISMATCH', 'method'),
    'abstract_property': ({REL: vp(IMPORTS + 'from abc import abstractmethod\n' + box(half_deco='    @property\n    @abstractmethod\n'))},
                          'MISMATCH', None),
    'class_attribute_value': ({REL: vp(IMPORTS + '\n\nclass BoxParameters(ABC):\n    length = 5.176\n    half_length = length / 2\n')},
                              'MISMATCH', 'class_attribute'),
    'length_is_a_data_descriptor_in_base': ({REL: vp(IMPORTS + box(length_prop='\n    @property\n    def length(self) -> float:\n'
                                                                             '        return 5.0\n'))}, 'MISMATCH', 'property'),
    'getattr_override_in_base': ({REL: vp(IMPORTS + box(extra='\n    def __getattr__(self, name):\n        return 0.0\n'))}, 'MISMATCH', None),
    'unknown_class_decorator': ({REL: vp(IMPORTS + 'from nuplan.util import register\n\n\n' + box(deco='@register\n'))}, 'MISMATCH', None),
    'external_non_stdlib_base': ({REL: vp(IMPORTS + 'from shapely.geometry import BoxParameters\n')}, 'MISMATCH', None),
    'not_defined_anywhere': ({REL: vp(IMPORTS + '\n\nclass BoxParameters(ABC):\n    length: float\n')}, 'MISMATCH', 'not_found'),
    'bound_twice_at_module_level': ({REL: vp(SAME + '\n\nBoxParameters = BoxParameters\n')}, 'MISMATCH', None),
}


def load_remote():
    ns = {'PAYLOAD_B64': base64.b64encode(b'{}').decode(), '__name__': 'remote_stage_b2'}
    exec(compile(REMOTE, 'remote_stage_b2.py', 'exec'), ns)
    return ns


def build(root, files):
    for rel, text in files.items():
        p = Path(root) / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode('utf-8'))


def in_process(ns):
    out, ok = {}, True
    for name, (files, want, want_src) in CASES.items():
        tmp = tempfile.mkdtemp(prefix='cl75_b2_')
        try:
            build(tmp, files)
            digest = hashlib.sha256((Path(tmp) / REL).read_bytes()).hexdigest()
            got = list(ns['analyse'](tmp, REL, digest, 20 * 1024))
            kinds = [k for k, _ in got]
            verdict = got[-1][1]
            src = dict(got).get('half_length_source', {}).get('source')
            reg = dict(got)['files_registered']['files']
            good = verdict['result'] == want and (want_src is None or src == want_src) and kinds[0] == 'vehicle_parameters_full'
            if name == 'imported_file_over_20kb':
                big = next(f for f in reg if f['path'].endswith('box_parameters.py'))
                good &= big['text'] is None and 'BoxParameters' in big['classes'] and bool(big['import_header'])
            out[name] = {'verdict': verdict['result'], 'expected': want, 'half_length_source': src, 'reason': verdict.get('reason'),
                         'matched_form': verdict.get('matched_form'), 'files_registered': len(reg), 'as_expected': good}
            ok &= good
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    # SHA changed -> stop before any analysis
    tmp = tempfile.mkdtemp(prefix='cl75_b2_')
    try:
        build(tmp, CASES['same_file_property_length_div_2_0'][0])
        got = list(ns['analyse'](tmp, REL, 'abef0f3869261467dec6d5641d0554efe99d9314d0338ccc77cbc6be9b3705d5', 20 * 1024))
        good = [k for k, _ in got] == ['sha_changed', 'verdict'] and got[-1][1]['result'] == 'STOP_SHA_CHANGED'
        out['sha_changed_stops'] = {'kinds': [k for k, _ in got], 'verdict': got[-1][1]['result'], 'as_expected': good}
        ok &= good
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return ok, out


def wsl(cmd, stdin=None):
    return subprocess.run(WSL + ['bash', '-c', cmd], input=stdin, capture_output=True, timeout=600)


def end_to_end():
    T = '/var/tmp/cl75_b2'
    out, ok = {}, True
    for name, want_rc, wrong_sha in (('same_file_property_length_div_2_0', 0, False), ('only_in_unexecuted_base_init', 6, False),
                                     ('wrong_form_div_3', 5, False), ('same_file_property_length_div_2_0', 3, True)):
        files = CASES[name][0]
        assert wsl('rm -rf %s && mkdir -p %s' % (T, T)).returncode == 0
        for rel, text in files.items():
            assert wsl('mkdir -p "$(dirname %s/%s)" && cat > %s/%s' % (T, rel, T, rel), stdin=text.encode('utf-8')).returncode == 0
        digest = hashlib.sha256(files[REL].encode('utf-8')).hexdigest()
        payload = {'devkit_root': T, 'vehicle_parameters_rel': REL, 'size_limit_bytes': 20 * 1024,
                   'vehicle_parameters_sha256': 'abef0f3869261467dec6d5641d0554efe99d9314d0338ccc77cbc6be9b3705d5' if wrong_sha else digest}
        script = 'PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload).encode()).decode() + REMOTE
        before = wsl('find %s -printf "%%p %%s %%T@\\n" | sort | sha256sum' % T).stdout
        cp = subprocess.run(WSL + ['bash', '-c', 'cd %s && python3 -B -I -S -' % T], input=script.encode(), capture_output=True, timeout=600)
        after = wsl('find %s -printf "%%p %%s %%T@\\n" | sort | sha256sum' % T).stdout
        rows = [json.loads(l) for l in cp.stdout.decode().splitlines() if l.startswith('{')]
        kinds = [r['kind'] for r in rows]
        good = cp.returncode == want_rc and before == after and kinds[0] == 'nvidia_smi' and kinds[-1] == 'done'
        out['%s%s' % (name, '__sha_changed' if wrong_sha else '')] = {'returncode': cp.returncode, 'expected_returncode': want_rc,
                                                                      'kinds': kinds, 'tree_unchanged': before == after,
                                                                      'python': next((r['python_version'] for r in rows if r['kind'] == 'identity'), None),
                                                                      'stderr_tail': cp.stderr.decode()[-500:], 'as_expected': good}
        ok &= good
    wsl('rm -rf %s' % T)
    return ok, out


def main():
    ns = load_remote()
    ok1, r1 = in_process(ns)
    ok2, r2 = end_to_end()
    out = {'remote_sha256': hashlib.sha256(REMOTE.encode('utf-8')).hexdigest(), 'in_process': r1, 'wsl_end_to_end': r2,
           'status': 'PASS' if ok1 and ok2 else 'FAIL'}
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if ok1 and ok2 else 1


if __name__ == '__main__':
    raise SystemExit(main())
