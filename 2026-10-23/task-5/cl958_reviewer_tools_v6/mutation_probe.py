"""Inject into a named assignment of a top-level Python function, then run its check."""
import argparse
import ast
import importlib.util
import inspect
from pathlib import Path
import sys
import textwrap

def main():
    parser = argparse.ArgumentParser(__doc__)
    for name in ("module", "function", "variable", "check"):
        parser.add_argument(name)
    replace = parser.add_mutually_exclusive_group(required=True)
    replace.add_argument("--value", help="Python literal")
    replace.add_argument("--transform", help="module function applied to original assigned value")
    a = parser.parse_args()
    path = Path(a.module).resolve()
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[path.stem] = module
    spec.loader.exec_module(module)
    fn = getattr(module, a.function)
    tree = ast.parse(textwrap.dedent(inspect.getsource(fn)))
    body = tree.body[0]
    if not isinstance(body, ast.FunctionDef) or body.decorator_list:
        parser.error("use an undecorated module-level function")
    assignments = []
    def visit(node):
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            return
        if isinstance(node, (ast.AnnAssign, ast.Assign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            if any(isinstance(t, ast.Name) and t.id == a.variable for t in targets):
                assignments.append(node)
        for child in ast.iter_child_nodes(node):
            visit(child)
    for statement in body.body:
        visit(statement)
    if len(assignments) != 1:
        parser.error("the function must contain one assignment to the named intermediate")
    calls = []
    transform = getattr(module, a.transform) if a.transform else None
    value = ast.literal_eval(a.value) if a.value is not None else None
    def injected(original):
        result = transform(original) if transform else value
        calls.append((original, result))
        return result
    assign = assignments[0]
    assign.value = ast.Call(ast.Name("_cl958_injection", ast.Load()), [assign.value], [])
    module._cl958_injection = injected
    exec(compile(ast.fix_missing_locations(tree), str(path), "exec"), vars(module))
    try:
        result = getattr(module, a.check)()
        if result not in (True, False, None):
            parser.error("check must assert, return bool or return None")
        failed = result is False
    except AssertionError:
        failed = True
    if not calls:
        parser.error("check did not reach the injected assignment")
    print("injection:", calls)
    print("check failed" if failed else "check did not fail")
    return int(not failed)

if __name__ == "__main__":
    sys.exit(main())
