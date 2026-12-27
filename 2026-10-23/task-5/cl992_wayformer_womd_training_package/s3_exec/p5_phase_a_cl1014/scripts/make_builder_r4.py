"""CL1014-04 remedy 2: build_eval_wf_r4.py = build_eval_wf_r3.py with numpy's non-SIMD argsort order at the three
argsort calls of the bound base_dataset.py (lines 624, 788, 916), through a proxy of that module's `np` (the bound
files are unchanged; every other numpy function is numpy's own). Any other argsort caller raises."""
import hashlib, pathlib, shutil
here = pathlib.Path(__file__).resolve().parent
src = (here / 'p5code_r3' / 'build_eval_wf_r3.py').read_text(encoding='utf-8')
assert hashlib.sha256(src.encode()).hexdigest() == '5fc32e81e92248ba400a202d9e20d0936b6cd01d35a59df554305359af18aa94'
def rep(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b)
src = rep(src, '"""CL1014 Wayformer WOMD P5 builder (r3:', '"""CL1014 Wayformer WOMD P5 builder (r4: non-SIMD argsort order at base_dataset lines 624/788/916, CL1014-04; r3:')
src = rep(src, 'usage: python -B -s build_eval_wf_r3.py', 'usage: python -B -s build_eval_wf_r4.py')
src = rep(src, 'import contextlib\n', 'import collections\nimport contextlib\n')
SHIM = '''ARGSORT_LINES = (624, 788, 916)   # the argsort calls of base_dataset.py c190bd89 (get_agent_data, get_map_data, manual split)


def install_scalar_argsort(base):
    """Route base_dataset's np.argsort through scalar_argsort (numpy's non-SIMD order); count calls per line."""
    import scalar_argsort
    real = np
    calls = collections.Counter()

    class NumpyProxy(types.ModuleType):
        def __getattr__(self, name):
            return getattr(real, name)

    proxy = NumpyProxy('numpy_scalar_argsort_proxy')

    def argsort(a, axis=-1, **kw):
        line = sys._getframe(1).f_lineno
        if line not in ARGSORT_LINES or kw:
            raise RuntimeError('argsort called from base_dataset line %d with %s: not one of the three bound calls' % (line, kw))
        calls[line] += 1
        return scalar_argsort.argsort(a, axis)

    proxy.argsort = argsort
    base.np = proxy
    return calls


def main(argv):'''
src = rep(src, '\ndef main(argv):', '\n' + SHIM)
src = rep(src, '    base, WayformerDataset, read_scenario = import_dataset(code)\n',
          '    base, WayformerDataset, read_scenario = import_dataset(code)\n    ARGSORT_CALLS = install_scalar_argsort(base)\n')
src = rep(src, "               'imported_sources': imported_sources(code),\n",
          "               'argsort_calls_by_line': {str(k): v for k, v in sorted(ARGSORT_CALLS.items())},\n               'imported_sources': imported_sources(code),\n")
out = here / 'p5code_r4' / 'build_eval_wf_r4.py'
with open(out, 'w', encoding='utf-8', newline='\n') as h: h.write(src)
for f in ('fingerprint.py', 'readback_check.py', 'compare_digests.py', 'builder_config.json', 'scan_check.py'):
    shutil.copyfile(here / 'p5code_r3' / f, here / 'p5code_r4' / f)
print('build_eval_wf_r4.py', hashlib.sha256(out.read_bytes()).hexdigest())
