"""Print the exact module-evaluated default names and their source assignments."""

import ast
import json
from pathlib import Path

here = Path(__file__).resolve().parent / 'py39'
source = (here / 'job_formal_local.py').read_text(encoding='utf-8')
test = (here / 'verify_consumers.py').read_text(encoding='utf-8')
program = ast.parse(source)
names = set()
for definition in program.body:
    if isinstance(definition, ast.FunctionDef):
        for default in definition.args.defaults + definition.args.kw_defaults:
            if default is not None:
                vars_in_default = sorted({item.id for item in ast.walk(default) if isinstance(item, ast.Name)})
                if vars_in_default:
                    names.update(vars_in_default)
                    print(json.dumps({'definition': definition.name, 'default_names': vars_in_default}))
for node in program.body:
    if isinstance(node, ast.Assign) and node.lineno < 55:
        print(json.dumps({'source_assignment': ast.get_source_segment(source, node)}))
for node in ast.parse(test).body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id == 'CONSTANTS':
        print(json.dumps({'loader_allowlist': ast.get_source_segment(test, node)}))
