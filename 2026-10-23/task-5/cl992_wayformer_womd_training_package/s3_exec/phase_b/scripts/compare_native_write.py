# CL992-S3 phase B step 1 (plan r2 section 4 item 1): compare CL447 wf_native.native_write with the E writer's
# native_write (W = E/run_dynamic_autobot_sample.py) line by line.  Takes each function's source by AST (first top-level
# def of that name), prints both digests, line counts, the number of equal lines in a difflib alignment, and the unified
# diff.  Reads the two files only.  usage: python -I -B compare_native_write.py WF_NATIVE W_FILE
import ast, difflib, hashlib, sys


def func_src(path, name='native_write'):
    text = open(path, encoding='utf-8').read()
    lines = text.splitlines()
    for node in ast.parse(text).body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            start = (node.decorator_list[0].lineno if node.decorator_list else node.lineno) - 1
            return lines[start:node.end_lineno], node.lineno, node.end_lineno
    raise SystemExit('no top-level def %s in %s' % (name, path))


def main(a, b):
    fa, la0, la1 = func_src(a)
    fb, lb0, lb1 = func_src(b)
    for tag, p, f, l0, l1 in (('WF', a, fa, la0, la1), ('W', b, fb, lb0, lb1)):
        print('%s %s lines %d-%d (%d) file_sha256 %s func_sha256 %s' % (tag, p, l0, l1, len(f), hashlib.sha256(open(p, 'rb').read()).hexdigest(),
                                                                        hashlib.sha256('\n'.join(f).encode()).hexdigest()))
    sm = difflib.SequenceMatcher(a=fa, b=fb, autojunk=False)
    eq = sum(bl.size for bl in sm.get_matching_blocks())
    print('EQUAL_LINES %d of WF %d and W %d; identical=%s' % (eq, len(fa), len(fb), fa == fb))
    for l in difflib.unified_diff(fa, fb, 'wf_native.native_write', 'W.native_write', lineterm='', n=1):
        print(l)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
