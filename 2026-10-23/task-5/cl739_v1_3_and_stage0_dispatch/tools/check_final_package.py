"""CL739 supplement 11 property 1: the final tree differs from r5 in exactly two files.
  - cl162/run_planted.py: ast.dump of old and new are equal; the only differing line is line 48; same line count;
  - inputs/addendum07_bound.md: SHA-256 equals the addendum 07 freeze candidate's;
  - every other file byte-identical (same file list).
Must-fail cases built in: a non-comment token changed in run_planted.py (AST differs); one byte of the 07 copy changed
(SHA differs); a third differing file (scope fails).
usage: python -I -B tools/check_final_package.py R5_CODE FINAL_CODE ADDENDUM07"""
import ast
import hashlib
import os
import sys

r5, final, a07 = sys.argv[1:4]
RP, A7 = 'cl162/run_planted.py', 'inputs/addendum07_bound.md'


def files(root):
    out = {}
    for base, dirs, fs in os.walk(root):
        dirs[:] = [d for d in dirs if d != '__pycache__']
        for f in fs:
            if f.endswith('.pyc'):
                continue
            p = os.path.join(base, f)
            out[os.path.relpath(p, root).replace(os.sep, '/')] = open(p, 'rb').read()
    return out


def sha(b):
    return hashlib.sha256(b).hexdigest()


def ast_same(a_src, b_src):
    return ast.dump(ast.parse(a_src)) == ast.dump(ast.parse(b_src))


def scope(fa, fb):
    if sorted(fa) != sorted(fb):
        return sorted(set(fa) ^ set(fb)), False
    diff = sorted(k for k in fa if fa[k] != fb[k])
    return diff, diff == sorted([RP, A7])


fa, fb = files(r5), files(final)
want7 = sha(open(a07, 'rb').read())
ok = {}
diff, ok['scope'] = scope(fa, fb)
print('CHECK scope observed differing=%s files r5=%d final=%d expected [%s, %s] %s'
      % (diff, len(fa), len(fb), RP, A7, 'PASS' if ok['scope'] else 'FAIL'))
a_src, b_src = fa[RP].decode('utf-8'), fb[RP].decode('utf-8')
ok['ast'] = ast_same(a_src, b_src)
print('CHECK ast_equal observed %s expected True %s' % (ok['ast'], 'PASS' if ok['ast'] else 'FAIL'))
la, lb = a_src.splitlines(), b_src.splitlines()
dl = [i + 1 for i, (x, y) in enumerate(zip(la, lb)) if x != y]
ok['lines'] = len(la) == len(lb) and dl == [48]
print('CHECK only_line_48 observed lines=%d/%d differing_lines=%s expected same count, [48] %s'
      % (len(la), len(lb), dl, 'PASS' if ok['lines'] else 'FAIL'))
print('  r5    48: %s' % la[47])
print('  final 48: %s' % lb[47])
got7 = sha(fb[A7])
ok['a07'] = got7 == want7
print('CHECK addendum07_copy observed %s expected %s %s' % (got7, want7, 'PASS' if ok['a07'] else 'FAIL'))
# must fail 1: a token outside comments
bad_src = b_src.replace('S07_TIMEOUT_S = 3600 ', 'S07_TIMEOUT_S = 3601 ', 1)
mf1 = bad_src != b_src and not ast_same(a_src, bad_src)
print('CHECK must_fail_token observed ast_equal=%s expected False %s' % (ast_same(a_src, bad_src), 'PASS' if mf1 else 'FAIL'))
# must fail 2: one byte of the 07 copy
b7 = bytearray(fb[A7]); b7[0] ^= 1
mf2 = sha(bytes(b7)) != want7
print('CHECK must_fail_a07_byte observed sha_equal=%s expected False %s' % (not mf2, 'PASS' if mf2 else 'FAIL'))
# must fail 3: a third differing file
fb3 = dict(fb); k3 = 'cl162/supp07.py'; fb3[k3] = fb3[k3] + b'\n'
d3, s3 = scope(fa, fb3)
mf3 = not s3
print('CHECK must_fail_third_file observed differing=%s scope_ok=%s expected scope_ok=False %s' % (d3, s3, 'PASS' if mf3 else 'FAIL'))
sys.exit(0 if all(ok.values()) and mf1 and mf2 and mf3 else 1)
