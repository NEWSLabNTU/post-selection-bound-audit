"""CL449 static reachability audit (brief item 9; spec 4 'Proof required before binding').

usage: python -B tests/static_audit.py CODE_ROOT OUT_JSON

1. Import-time statements: every top-level statement of every module in the deployed code list that is not an import,
   a def / class, a docstring, a literal assignment, an assert or the __main__ guard is listed with its calls.
2. Call graph: from cl449/worker.py main() and cl449/supervisor.py main(), calls are resolved through the import aliases of
   each module (module.function, same-module function, class -> all its methods) across cl449 and the frozen modules.
3. Sinks: in every reachable function, each call that can create output (open, os file / permission calls, print, logging,
   sys.stdout / stderr, json.dump, np.save / savez, subprocess, os.write, socket) and each forbidden historical entry
   (load_env, Reporter, train, fit_and_score, nested, final_policy, predict, run_pipeline, score_ledger, report writers).
External libraries (numpy, torch, h5py, stdlib) are leaves; their dynamic behaviour is covered by the strace audit.
"""
import ast
import json
import os
import sys

MODULES = {
    'cl449.worker': 'cl449/worker.py', 'cl449.supervisor': 'cl449/supervisor.py', 'cl449.receipt': 'cl449/receipt.py',
    'cl449.wire': 'cl449/wire.py', 'cl449.codefiles': 'cl449/codefiles.py', 'cl449.inputs': 'cl449/inputs.py',
    'cl449.truth': 'cl449/truth.py', 'cl449.fitcore': 'cl449/fitcore.py', 'cl449.pdiff': 'cl449/pdiff.py',
    'cl449.seal': 'cl449/seal.py', 'cl449.realbind': 'cl449/realbind.py',
    'cl240_core': 'frozen/cl259/cl240_core.py', 'cl243_core': 'frozen/cl259/cl243_core.py',
    'cl244_core': 'frozen/cl259/cl244_core.py', 'cl245_core': 'frozen/cl259/cl245_core.py',
    'cl247_core': 'frozen/cl259/cl247_core.py', 'cl248_core': 'frozen/cl259/cl248_core.py',
    'cl253_core': 'frozen/cl259/cl253_core.py', 'cl259_core': 'frozen/cl259/cl259_core.py',
    'cl162.core': 'frozen/cl162v12/cl162/core.py', 'cl162.features_v1': 'frozen/cl162v12/cl162/features_v1.py',
    'cl131.common': 'frozen/cl131/cl131/common.py', 'cl131.ledger': 'frozen/cl131/cl131/ledger.py',
    'cl131.cache_build': 'frozen/cl131/cl131/cache_build.py', 'cl131.scoring': 'frozen/cl131/cl131/scoring.py',
    'cl131.native_rows': 'frozen/cl131/cl131/native_rows.py', 'cl131.semantics': 'frozen/cl131/cl131/semantics.py',
    'cl131.model_adapter': 'frozen/cl131/cl131/model_adapter.py',
    'ego_scorer': 'frozen/scorer/ego_scorer.py', 'reference_predictors': 'frozen/scorer/reference_predictors.py',
}
SINK_NAMES = {'open', 'print', 'os.write', 'os.open', 'os.remove', 'os.unlink', 'os.rename', 'os.replace', 'os.mkdir',
              'os.makedirs', 'os.chmod', 'os.rmdir', 'shutil.rmtree', 'shutil.copy', 'shutil.copyfile', 'json.dump',
              'np.save', 'np.savez', 'subprocess.Popen', 'subprocess.run', 'os.dup2', 'os.kill', 'os.fsync', 'os.pipe',
              'h5py.File', 'torch.save', 'socket.socket', 'tempfile.mkstemp', 'tempfile.mkdtemp', 'os.system',
              'sys.stdout.write', 'sys.stderr.write', 'os.link', 'os.fchmod', 'fcntl.flock', 'os.pread', 'os.dup2'}
SINK_PREFIX = ('logging.', 'log.', 'warnings.warn')
# objects passed as parameters: which module they are (fixed by the call sites in cl449/worker.py)
HINTS = {'cl449.fitcore': (('fd.PC.', 'cl162.core.'), ('PC.', 'cl162.core.')),
         'cl449.pdiff': (('PC.', 'cl162.core.'),),
         'cl449.inputs': (('PC.', 'cl162.core.'), ('FV.', 'cl162.features_v1.'), ('L.', 'cl131.ledger.'),
                          ('CB.', 'cl131.cache_build.'), ('common.', 'cl131.common.')),
         'cl449.truth': (('SC.', 'cl131.scoring.'),),
         'cl449.worker': (('ES.', 'ego_scorer.'),),
         'cl131.scoring': (('ES.', 'ego_scorer.'),),
         'cl245_core': (('PC.', 'cl162.core.'),)}
FORBIDDEN = {'load_env', 'Reporter', 'train', 'fit_and_score', 'nested', 'final_policy', 'predict', 'run_pipeline',
             'score_ledger', 'candidate_table', 'select_candidate', 'window_values', 'save_arrays', 'add_arm', 'qblock',
             'paired', 'strip', 'avg_tree', 'mean_q', 'run_ledger', 'build_cache', 'atomic_write_json', 'append_jsonl'}


def dotted(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        d = dotted(node.value)
        return None if d is None else d + '.' + node.attr
    return None


class Mod:
    def __init__(self, name, path):
        self.name, self.path = name, path
        self.tree = ast.parse(open(path, 'rb').read())
        self.alias = {}           # local name -> module name or (module, attr)
        self.funcs = {}           # qualified local name -> FunctionDef
        self.classes = {}
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Import):
                for a in node.names:
                    self.alias[a.asname or a.name.split('.')[0]] = a.name if a.asname else a.name.split('.')[0]
            elif isinstance(node, ast.ImportFrom):
                base = node.module or ''
                if node.level:
                    base = name.rsplit('.', 1)[0] + ('.' + base if base else '')
                for a in node.names:
                    full = base + '.' + a.name
                    self.alias[a.asname or a.name] = full if full in MODULES else (base, a.name)
        for node in self.tree.body:
            if isinstance(node, ast.FunctionDef):
                self.funcs[node.name] = node
            elif isinstance(node, ast.ClassDef):
                self.classes[node.name] = [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
                for n in node.body:
                    if isinstance(n, ast.FunctionDef):
                        self.funcs[node.name + '.' + n.name] = n
            elif isinstance(node, ast.If):            # __main__ guard bodies: functions defined at top level only
                pass
        self.module_level = [n for n in self.tree.body if not isinstance(n, (ast.FunctionDef, ast.ClassDef))]
        # nested functions (closures) are part of their parent; record them too
        for fname, fn in list(self.funcs.items()):
            for n in ast.walk(fn):
                if isinstance(n, ast.FunctionDef) and n is not fn:
                    self.funcs.setdefault(fname + '.<' + n.name + '>', n)


def top_level(mod):
    out = []
    for node in mod.tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.ClassDef, ast.Assert)):
            continue
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue
        if isinstance(node, ast.If) and isinstance(node.test, ast.Compare) and dotted(node.test.left) == '__name__':
            out.append({'line': node.lineno, 'kind': '__main__ guard (not executed on import)'})
            continue
        calls = sorted({dotted(n.func) or '<expr>' for n in ast.walk(node) if isinstance(n, ast.Call)})
        if isinstance(node, (ast.Assign, ast.AnnAssign)) and not calls:
            continue
        out.append({'line': node.lineno, 'kind': type(node).__name__, 'calls': calls,
                    'text': ast.get_source_segment(open(mod.path, encoding='utf-8', errors='replace').read(), node)[:160]})
    return out


def resolve(mods, mod, fname_ctx, call):
    d = dotted(call.func)
    if d is None:
        return [], None
    for src, dst in HINTS.get(mod.name, ()):
        if d.startswith(src):
            d = dst + d[len(src):]
            break
    for mname in sorted(mods, key=len, reverse=True):        # fully qualified module.function
        if d.startswith(mname + '.') and '.' in mname:
            rest = d[len(mname) + 1:]
            m2 = mods[mname]
            first = rest.split('.')[0]
            if first in m2.funcs:
                return [(mname, first)], d
            if first in m2.classes:                           # conservative: a touched class brings all its methods
                return [(mname, first + '.' + m) for m in m2.classes[first]], d
            return [], d
    head, _, rest = d.partition('.')
    targets = []
    if not rest:
        if head in mod.funcs:
            targets.append((mod.name, head))
        elif head in mod.classes:
            targets += [(mod.name, head + '.' + m) for m in mod.classes[head]]
        elif head in mod.alias and isinstance(mod.alias[head], tuple):
            mname, attr = mod.alias[head]
            if mname in mods:
                m2 = mods[mname]
                if attr in m2.funcs:
                    targets.append((mname, attr))
                elif attr in m2.classes:
                    targets += [(mname, attr + '.' + m) for m in m2.classes[attr]]
        # closures defined in the same function
        for k in mod.funcs:
            if k.endswith('.<' + head + '>') and k.startswith(fname_ctx.split('.<')[0]):
                targets.append((mod.name, k))
    else:
        tgt = mod.alias.get(head)
        if isinstance(tgt, str) and tgt in mods:
            m2 = mods[tgt]
            first = rest.split('.')[0]
            if first in m2.funcs:
                targets.append((tgt, first))
            elif first in m2.classes:
                ms = rest.split('.')
                if len(ms) > 1 and first + '.' + ms[1] in m2.funcs:
                    targets.append((tgt, first + '.' + ms[1]))
                else:
                    targets += [(tgt, first + '.' + m) for m in m2.classes[first]]
        if head == 'self':
            cls = fname_ctx.split('.')[0]
            if cls in mod.classes and rest.split('.')[0] in mod.classes[cls]:
                targets.append((mod.name, cls + '.' + rest.split('.')[0]))
    canon = d
    if head in mod.alias:
        a = mod.alias[head]
        canon = (a if isinstance(a, str) else a[0] + '.' + a[1]) + ('.' + rest if rest else '')
    return targets, canon


# every reachable output-capable call must fall in one declared class; anything else fails the audit
ALLOW = [
    # (function prefix, call, category)
    ('cl449.codefiles:sha256_file', 'open', 'read: code'),
    ('cl449.inputs:', 'open', 'read: bound label-free inputs'),
    ('cl131.common:', 'open', 'read: bound label-free inputs / gate files (frozen CL131 readers)'),
    ('cl162.core:Dev', 'open', 'read: bound feature table (frozen PC.Dev)'),
    ('cl162.core:sha256_file', 'open', 'read: bound feature table'),
    ('cl131.scoring:H5Truth.__init__', 'h5py.File', 'read: dev H5, real mode only, read-only, after the release gate'),
    ('cl449.worker:check_release', 'open', 'read: release file (real mode)'),
    ('cl449.worker:run', 'open', 'read: unlock file (real mode)'),
    ('cl449.worker:read_snapshot', 'os.pread', 'read: binding snapshot descriptor'),
    ('cl449.seal:read_fd', 'os.pread', 'read: own unnamed handoff (read-back)'),
    ('cl449.seal:read_file', 'open', 'read: (unused by the entry; kept for tests)'),
    ('cl449.seal:write_fd', 'os.write', 'PRIVATE: unnamed handoff file'),
    ('cl449.seal:write_fd', 'os.fsync', 'PRIVATE: unnamed handoff file'),
    ('cl449.seal:write_file', 'open', 'PRIVATE (unused by the entry; kept for tests)'),
    ('cl449.seal:write_file', 'os.fsync', 'PRIVATE (unused by the entry)'),
    ('cl449.seal:fsync_dir', 'os.open', 'PRIVATE: directory fsync (read-only open)'),
    ('cl449.seal:fsync_dir', 'os.fsync', 'PRIVATE: directory fsync'),
    ('cl449.worker:run', 'os.open', 'PRIVATE: O_TMPFILE in private pending'),
    ('cl449.worker:run', 'os.fsync', 'PRIVATE: unnamed handoff'),
    ('cl449.worker:run', 'os.fchmod', 'PRIVATE: permission removed before naming'),
    ('cl449.worker:run', 'os.link', 'PRIVATE -> SEAL: pending/HANDOFF.bin at the slot'),
    ('cl449.worker:run', 'os.kill', 'fixture only (stand-in): partial write / kill after link / SIGSEGV'),
    ('cl449.worker:run.<', 'os.kill', 'fixture only (stand-in): partial write'),
    ('cl449.worker:main', 'os.write', 'RECEIPT path: the one fixed wire record on the inherited pipe'),
    ('cl449.worker:_quiet', 'os.open', 'stream setup: /dev/null'),
    ('cl449.worker:_quiet', 'os.dup2', 'stream setup: fds 0-2 -> /dev/null'),
    ('cl449.worker:_quiet', 'open', 'stream setup: sys.stdout / sys.stderr -> os.devnull'),
    ('cl449.worker:_quiet', 'logging.disable', 'stream setup: logging off'),
    ('cl449.worker:noise', '', 'fixture only (stand-in): text sent to /dev/null'),
    ('cl449.supervisor:_devnull_stdio', 'os.open', 'stream setup: /dev/null'),
    ('cl449.supervisor:_devnull_stdio', 'os.dup2', 'stream setup: fds 0-2 -> /dev/null'),
    ('cl449.supervisor:_link_unnamed', 'os.open', 'RECEIPT / SEAL: O_TMPFILE (no temporary name)'),
    ('cl449.supervisor:_link_unnamed', 'os.write', 'RECEIPT / SEAL: unnamed file'),
    ('cl449.supervisor:_link_unnamed', 'os.fsync', 'RECEIPT / SEAL'),
    ('cl449.supervisor:_link_unnamed', 'os.fchmod', 'RECEIPT 0444 / SEAL.json 000 before naming'),
    ('cl449.supervisor:_link_unnamed', 'os.link', 'RECEIPT: public/LAUNCH_ID/RECEIPT.json; SEAL: pending/SEAL.json'),
    ('cl449.supervisor:_fsync_dir', 'os.open', 'directory fsync (read-only open)'),
    ('cl449.supervisor:_fsync_dir', 'os.fsync', 'directory fsync'),
    ('cl449.supervisor:_remove_unread', 'os.chmod', 'PRIVATE: unsealed residue made removable'),
    ('cl449.supervisor:_remove_unread', 'shutil.rmtree', 'PRIVATE: unsealed residue deleted unread'),
    ('cl449.supervisor:_receipts', 'open', 'read: committed receipts (public)'),
    ('cl449.supervisor:_run', 'open', 'read: binding (once)'),
    ('cl449.supervisor:_run', 'os.makedirs', 'run-root layout (private, sealed)'),
    ('cl449.supervisor:_run', 'os.mkdir', 'PRIVATE: pending / home / tmp'),
    ('cl449.supervisor:_run', 'os.chmod', 'PRIVATE 0300 / sealed 000'),
    ('cl449.supervisor:_run', 'os.open', 'PRIVATE: lock file; unnamed binding snapshot'),
    ('cl449.supervisor:_run', 'fcntl.flock', 'system lock'),
    ('cl449.supervisor:_run', 'os.write', 'PRIVATE: unnamed binding snapshot'),
    ('cl449.supervisor:_run', 'os.fchmod', 'PRIVATE: snapshot permission removed'),
    ('cl449.supervisor:_run', 'os.pipe', 'record pipe'),
    ('cl449.supervisor:_run', 'subprocess.Popen', 'the worker (stdio /dev/null)'),
    ('cl449.supervisor:_run', 'os.kill', 'fixture only (stand-in): supervisor kill before / after the receipt'),
    ('cl449.supervisor:_run', 'os.rename', 'SEAL: pending -> sealed/sSYSTEM after the receipt'),
    ('cl449.supervisor:main', 'os.makedirs', 'public root'),
    ('cl449.supervisor:main', 'os.mkdir', 'public/LAUNCH_ID attempt marker'),
]


def classify(snk):
    for pre, call, cat in ALLOW:
        if snk['function'].startswith(pre) and (call == '' or snk['call'] == call or snk['call'].endswith('.' + call)):
            return cat
    return None


def inventory(root, mods):
    """Every deployed Python module: analysed (reachable graph above) or not imported by any analysed module."""
    import re as _re
    sys.path.insert(0, root)
    from cl449 import codefiles
    analysed = set(MODULES.values())
    imported = set()
    for m in mods.values():
        for node in ast.walk(m.tree):
            if isinstance(node, ast.ImportFrom) and node.module:
                base = node.module
                if node.level:
                    base = m.name.rsplit('.', 1)[0] + '.' + base
                imported.add(base)
                for a in node.names:
                    imported.add(base + '.' + a.name)
            elif isinstance(node, ast.Import):
                for a in node.names:
                    imported.add(a.name)
    rows, unanalysed = [], []
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x != '__pycache__')
        for f in sorted(files):
            if not f.endswith('.py'):
                continue
            rel = os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/')
            executable = rel in codefiles.CODE_FILES
            modname = _re.sub(r'^frozen/(cl259|cl162v12|cl131|scorer)/', '', rel)[:-3].replace('/', '.')
            if rel in analysed:
                kind = 'analysed (in the entry graph)'
            elif not executable:
                kind = 'test tooling, not in the code manifest, never imported by an entry module'
            elif modname in imported or modname.endswith('__init__'):
                kind = 'imported package initializer / module'
            else:
                kind = 'deployed, not imported by any analysed module'
            if executable and kind == 'imported package initializer / module' and not modname.endswith('__init__'):
                unanalysed.append(rel)
            rows.append({'file': rel, 'executable': executable, 'kind': kind})
    return {'modules': rows, 'unanalysed_executable': unanalysed}


def main(argv):
    root, out = argv[1], argv[2]
    mods = {n: Mod(n, os.path.join(root, p)) for n, p in MODULES.items()}
    result = {'import_time': {n: top_level(m) for n, m in mods.items()}, 'entries': {}}
    for entry in (('cl449.worker', '<module>'), ('cl449.supervisor', '<module>')):
        seen, stack, sinks, forbidden, external = set(), [entry], [], [], {}
        while stack:
            cur = stack.pop()
            if cur in seen:
                continue
            seen.add(cur)
            mod = mods[cur[0]]
            if cur[1] == '<module>':
                nodes = [x for top in mod.module_level for x in ast.walk(top)]
            else:
                fn = mod.funcs.get(cur[1])
                if fn is None:
                    continue
                nodes = list(ast.walk(fn))
            for node in nodes:
                if not isinstance(node, ast.Call):
                    continue
                targets, canon = resolve(mods, mod, cur[1], node)
                for t in targets:
                    if t not in seen:
                        stack.append(t)
                if canon is None:
                    continue
                short = canon.replace('numpy.', 'np.')
                last = canon.split('.')[-1]
                if short in SINK_NAMES or canon in SINK_NAMES or short.startswith(SINK_PREFIX) or last == 'open' and '.' not in canon:
                    mode = None
                    if last == 'open' and len(node.args) > 1 and isinstance(node.args[1], ast.Constant):
                        mode = node.args[1].value
                    sinks.append({'function': '%s:%s' % cur, 'line': node.lineno, 'call': canon, 'mode': mode})
                if last in FORBIDDEN and any(canon.startswith(mn + '.') for mn in mods):
                    forbidden.append({'function': '%s:%s' % cur, 'line': node.lineno, 'call': canon})
                if last in FORBIDDEN and targets:
                    forbidden.append({'function': '%s:%s' % cur, 'line': node.lineno, 'call': canon, 'resolved': True})
                if not targets:
                    external.setdefault(canon.split('.')[0], set()).add(canon)
        result['entries']['%s:%s' % entry] = {
            'reachable': sorted('%s:%s' % s for s in seen if s[1] in mods[s[0]].funcs or s[1] == '<module>'),
            'sinks': sorted(sinks, key=lambda s: (s['function'], s['line'])),
            'forbidden_calls': forbidden,
            'external_leaf_calls': {k: sorted(v) for k, v in sorted(external.items())}}
    unclassified = []
    for e, r in result['entries'].items():
        for snk in r['sinks']:
            cat = classify(snk)
            snk['category'] = cat
            if cat is None:
                unclassified.append(snk)
    result['unclassified_sinks'] = unclassified
    result['inventory'] = inventory(root, mods)
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=1, sort_keys=True)
    for e, r in result['entries'].items():
        print(e, 'reachable', len(r['reachable']), 'sinks', len(r['sinks']), 'forbidden', len(r['forbidden_calls']))
    print('unclassified', len(unclassified), 'modules', len(result['inventory']['modules']),
          'unanalysed_executable', result['inventory']['unanalysed_executable'])
    for snk in unclassified:
        print('  UNCLASSIFIED', snk['function'], snk['line'], snk['call'])
    bad = unclassified or any(r['forbidden_calls'] for r in result['entries'].values()) \
        or result['inventory']['unanalysed_executable']
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
