"""Per-function source digests of two versions of a module (top-level functions, classes and their methods, and the
remaining module-level statements as one block).  usage: func_digests.py OLD NEW  -> JSON on stdout"""
import ast, hashlib, json, sys


def digests(path):
    src = open(path, 'rb').read().decode('utf-8')
    tree = ast.parse(src)
    out, rest = {}, []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            seg = ast.get_source_segment(src, node, padded=True)
            out[('class ' if isinstance(node, ast.ClassDef) else 'def ') + node.name] = hashlib.sha256(seg.encode()).hexdigest()
            if isinstance(node, ast.ClassDef):
                for m in node.body:
                    if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        out['def %s.%s' % (node.name, m.name)] = hashlib.sha256(
                            ast.get_source_segment(src, m, padded=True).encode()).hexdigest()
        else:
            rest.append(ast.get_source_segment(src, node, padded=True))
    out['<module-level statements>'] = hashlib.sha256('\n'.join(rest).encode()).hexdigest()
    return out


a, b = digests(sys.argv[1]), digests(sys.argv[2])
names = sorted(set(a) | set(b))
rows = [{'name': n, 'old': a.get(n), 'new': b.get(n), 'same': a.get(n) == b.get(n)} for n in names]
print(json.dumps({'old_file_sha256': hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest(),
                  'new_file_sha256': hashlib.sha256(open(sys.argv[2], 'rb').read()).hexdigest(),
                  'changed': [r['name'] for r in rows if not r['same']], 'n_units': len(rows), 'units': rows}, indent=1))
