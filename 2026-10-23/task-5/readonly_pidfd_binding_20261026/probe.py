import ctypes
import json
import os
import platform
import signal
import sys
import sysconfig


def interface(module, name):
    exists = hasattr(module, name)
    value = getattr(module, name, None)
    row = {"exists": exists, "callable": callable(value) if exists else False}
    if exists and not callable(value):
        row["type"] = type(value).__name__
        if isinstance(value, (int, str, bool)):
            row["value"] = value
    return row


def symbol(library, name):
    try:
        value = getattr(library, name)
    except AttributeError:
        return {"exists": False, "callable": False}
    return {"exists": True, "callable": callable(value)}


def main():
    libc = ctypes.CDLL(None, use_errno=True)
    config = sysconfig.get_config_vars()
    pidfd_config = {
        key: config[key]
        for key in sorted(config)
        if "PIDFD" in key.upper()
    }
    names = {
        "os": [
            "fork",
            "waitpid",
            "waitstatus_to_exitcode",
            "setsid",
            "sched_getaffinity",
            "sched_setaffinity",
            "pidfd_open",
            "kill",
            "O_PATH",
            "O_NOFOLLOW",
            "O_CLOEXEC",
        ],
        "signal": ["pidfd_send_signal", "alarm", "signal"],
    }
    result = {
        "schema": "readonly-pidfd-binding-v1",
        "operation": "EXISTENCE_AND_SYMBOL_LOOKUP_ONLY",
        "actions_not_performed": [
            "pidfd_open",
            "pidfd_send_signal",
            "fork",
            "waitpid",
            "setsid",
            "sched_setaffinity",
            "kill",
            "alarm",
            "signal_handler_change",
        ],
        "python": {
            "executable": sys.executable,
            "realpath": os.path.realpath(sys.executable),
            "version": sys.version,
            "version_info": list(sys.version_info),
            "implementation": platform.python_implementation(),
            "platform": sys.platform,
        },
        "uname": dict(zip(("sysname", "nodename", "release", "version", "machine"), os.uname())),
        "sysconfig": {
            "platform": sysconfig.get_platform(),
            "python_version": sysconfig.get_python_version(),
            "pidfd_items": pidfd_config,
        },
        "interfaces": {
            "os": {name: interface(os, name) for name in names["os"]},
            "signal": {name: interface(signal, name) for name in names["signal"]},
        },
        "libc_symbols": {
            name: symbol(libc, name)
            for name in ("pidfd_open", "pidfd_send_signal", "syscall")
        },
    }
    sys.stdout.write(json.dumps(result, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
