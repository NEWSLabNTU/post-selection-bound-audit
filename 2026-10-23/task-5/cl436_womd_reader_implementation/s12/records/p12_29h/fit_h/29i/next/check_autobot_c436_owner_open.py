"""Check only the C4513 supervisor substitution. No owner or common job executes."""

import ast
import hashlib
import inspect
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import autobot_c436_owner_r2 as owner

OLD = '1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad'
NEW = 'ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e'


def require(label, observed, expected):
    print(f'{label}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise AssertionError(label)


def calls(node, qualified_name):
    return [n for n in ast.walk(node) if isinstance(n, ast.Call) and ast.unparse(n.func) == qualified_name]


def main():
    old = (HERE / 'autobot_c436_owner.py').read_bytes()
    new = (HERE / 'autobot_c436_owner_r2.py').read_bytes()
    expected = old.replace(b'/supervise_p12.py', b'/supervise_p12_open.py').replace(OLD.encode(), NEW.encode())
    require('only_supervisor_filename_and_digest_changed', new == expected, True)
    require('single_old_pin_is_not_accepted', new.replace(NEW.encode(), OLD.encode()) != expected, True)

    downstream = owner.bind_supervisor()
    raw = Path(downstream.__file__).read_bytes()
    require('imported_only_revised_supervisor', (Path(downstream.__file__).name, hashlib.sha256(raw).hexdigest()),
            ('supervise_p12_open.py', NEW))
    require('previous_supervisor_not_imported', 'supervise_p12' in sys.modules, False)
    require('unchanged_worker_signature', tuple(inspect.signature(downstream.worker).parameters), ('cell', 'owner'))

    node = {n.name: n for n in ast.parse(raw).body if isinstance(n, ast.FunctionDef)}
    opened, invoked, wrote = (calls(node['worker'], name) for name in ('os.fdopen', 'owner', 'stream.write'))
    require('single_fd_and_single_owner', (len(opened), len(invoked), len(wrote)), (1, 1, 1))
    require('fd_opened_before_owner_writes_after', opened[0].lineno < invoked[0].lineno < wrote[0].lineno, True)
    waited, finalized = (calls(node['supervise'], name) for name in ('subprocess.run', '_finish'))
    require('waited_before_finalize', len(waited) == len(finalized) == 1
            and waited[0].lineno < finalized[0].lineno, True)
    require('one_common_after_wait_and_no_local_after_wait',
            (len(calls(node['_finish'], 'meter.after_wait')), len(calls(ast.parse(new), 'meter.after_wait'))),
            (1, 0))


if __name__ == '__main__':
    main()
