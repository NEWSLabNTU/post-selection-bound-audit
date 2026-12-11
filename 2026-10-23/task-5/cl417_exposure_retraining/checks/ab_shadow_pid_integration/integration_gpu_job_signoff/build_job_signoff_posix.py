"""Run the unchanged builder with the target's POSIX path rules on Windows."""

import json
import os
import posixpath
import sys
from types import SimpleNamespace

import build_job_signoff as builder

sys.path.insert(0, str(builder.NATIVE))
import entry_config
import entry_stop


def main():
    path = builder.ROOT + "/control/native_stop.json"
    value = {"control_path": path}
    expected_problem = "control_path must be a normal absolute path"
    observed = entry_stop.config_problem(value)
    print(json.dumps({"diagnosis": "Windows path semantics", "path": path,
                      "expected_windows_problem": expected_problem,
                      "observed_windows_problem": observed,
                      "windows_normpath": os.path.normpath(path),
                      "posix_normpath": posixpath.normpath(path)},
                     sort_keys=True), flush=True)
    if os.name == "nt" and observed != expected_problem:
        raise ValueError("unexpected local path diagnostic")
    entry_stop.os = SimpleNamespace(path=posixpath, sep="/")
    entry_config.os = SimpleNamespace(path=posixpath, sep="/")
    if entry_stop.config_problem(value) is not None:
        raise ValueError("native POSIX path check remains blocked")
    if entry_stop.config_problem({"control_path": path + "/../bad"}) is None:
        raise ValueError("the native check must refuse a noncanonical path")
    builder.main()


if __name__ == "__main__":
    main()
