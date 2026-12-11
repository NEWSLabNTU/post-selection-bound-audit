"""CL999G unsigned runner draft. Do not deploy or run with production inputs."""
import importlib.util
import os
from pathlib import Path
import sys


def main():
    root = Path(__file__).resolve().parent
    path = root / "join_entry.py"
    spec = importlib.util.spec_from_file_location("cl999g_join_entry_audit", path)
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(root))
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return run_with_audit_pipe(module, [str(path), *sys.argv[1:]])


def run_with_audit_pipe(module, argv):
    with os.fdopen(os.dup(sys.stdout.fileno()), "w", encoding="utf-8") as audit_stream:
        return module.main(argv, audit_stream=audit_stream)


if __name__ == "__main__":
    sys.exit(main())
