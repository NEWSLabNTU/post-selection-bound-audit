"""CL v0.98 note e297b6a3... point 4, local and static: the native base_dataset (read at training) against the provenance copy (run when the H5 was written).  No network.  Compares the read path function by function on the parsed text, and what the whole-file difference is.
What it can show is that the code is the same; it cannot show that the H5, the provenance file or the training tensors are equivalent."""
import ast
import hashlib
import json
from pathlib import Path

T5 = Path(__file__).resolve().parent.parent.parent
NATIVE = T5 / 'readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py'
COPY = T5 / 'cl81_b0_supplement/deploy/task_CL76_supplement_v1/base_dataset_provenance.py'
NATIVE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
COPY_SHA = '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6'
TAG = b'# CL61-PROVENANCE'
# The methods a cached read reaches in the training entry; load_data is compared whole, its write branch included.
READ_PATH = ('__init__', 'load_data', 'get_data_list', '__len__', '_get_file', '__getitem__', 'close_files', 'collate_fn')
WRITE_ONLY = ('process_data_chunk', 'preprocess', 'process', 'postprocess', 'get_agent_data')


def methods(data):
    tree = ast.parse(data)
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == 'BaseDataset')
    return {m.name: m for m in cls.body if isinstance(m, ast.FunctionDef)}, tree


def dump(node):
    return hashlib.sha256(ast.dump(node, include_attributes=False).encode('utf-8')).hexdigest()


def compare(native, copy):
    a, tree_a = methods(native)
    b, tree_b = methods(copy)
    out = {'read_path': {}, 'other_methods_differing': sorted(k for k in set(a) & set(b) if dump(a[k]) != dump(b[k])), 'methods_only_in_one': sorted(set(a) ^ set(b))}
    for name in READ_PATH:
        out['read_path'][name] = {'same': name in a and name in b and dump(a[name]) == dump(b[name]), 'native_ast_sha256': dump(a[name]) if name in a else None}
    imports = lambda tree: [ast.dump(n) for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom))]
    out['module_imports_same'] = imports(tree_a) == imports(tree_b)
    kept = b''.join(line for line in copy.splitlines(True) if TAG not in line)
    out['tagged_lines'] = sum(1 for line in copy.splitlines() if TAG in line)
    out['removing_tagged_lines_gives_the_native_bytes'] = kept == native
    return out


def main():
    native, copy = NATIVE.read_bytes(), COPY.read_bytes()
    if hashlib.sha256(native).hexdigest() != NATIVE_SHA or hashlib.sha256(copy).hexdigest() != COPY_SHA:
        raise SystemExit('a bound file differs')
    out = dict(compare(native, copy), native_sha256=NATIVE_SHA, provenance_copy_sha256=COPY_SHA,
               scope='the code of these two files only; not the H5, the provenance file, the training tensors or batch 0007 itself; the real read and membership checks of T3 stay')
    print(json.dumps(out, indent=1, sort_keys=True))
    Path(__file__).with_name('BASE_DATASET_READ_COMPARE.json').write_bytes((json.dumps(out, indent=1, sort_keys=True) + '\n').encode('utf-8'))
    if not all(r['same'] for r in out['read_path'].values()):
        raise SystemExit('the read path differs')


if __name__ == '__main__':
    main()
