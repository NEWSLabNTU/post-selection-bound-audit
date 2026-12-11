"""Build a local-only relay revision against the unchanged approved receiver."""

import ast
import difflib
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEST = HERE.parent / 'supp12_spooled_r5_20261202'


def main():
    DEST.mkdir(exist_ok=True)
    original = (HERE / 'relay_pc_r4.py').read_text(encoding='utf8')
    assert hashlib.sha256(original.encode()).hexdigest() == '71f63e3605429601e41b11014a8a4bab8c94ff33737e2d505ea7b51882864dd3'
    lines = original.splitlines(keepends=True)
    for node in reversed(ast.parse(original).body):
        if isinstance(node, ast.FunctionDef) and node.name in ('request', 'sender_range', 'send'):
            del lines[node.lineno - 1:node.end_lineno]
    text = ''.join(lines)
    insertion = (HERE / 'spooled_send_r5.py').read_text(encoding='utf8')
    text = text.replace('def transfer(', insertion + '\n\ndef transfer(', 1)
    text = text.replace('relay_resume_r4_events.jsonl', 'relay_resume_r5_events.jsonl')
    compile(text, 'relay_pc_r5.py', 'exec')
    controller_sha = hashlib.sha256(text.encode()).hexdigest()
    launcher = (HERE / 'launch_relay_r4.ps1').read_text(encoding='utf8')
    launcher = launcher.replace('relay_pc_r4.py', 'relay_pc_r5.py').replace('nuplan_r4', 'nuplan_r5')
    launcher = launcher.replace('71f63e3605429601e41b11014a8a4bab8c94ff33737e2d505ea7b51882864dd3', controller_sha)
    files = {'relay_pc_r5.py': text.encode(), 'launch_relay_r5.ps1': launcher.encode(),
             'r4_to_r5.diff': ''.join(difflib.unified_diff(original.splitlines(True), text.splitlines(True),
                                  fromfile='relay_pc_r4.py', tofile='relay_pc_r5.py')).encode()}
    for name in ('relay_receipt_142_r4.py', 'resume_binding_r3.json', 'stage_relay_r4_142.sh',
                 '142_stage_r4_meta.json', '142_stage_r4_stdout.txt'):
        files[name] = (HERE / name).read_bytes()
    for name, raw in files.items():
        with (DEST / name).open('xb') as stream:
            stream.write(raw)
        print(name, hashlib.sha256(raw).hexdigest())


if __name__ == '__main__':
    main()
