"""Keep Python, native file-descriptor and inherited child streams private."""
from contextlib import contextmanager, redirect_stderr, redirect_stdout
import os
from pathlib import Path
import sys


@contextmanager
def private_streams(directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    for stream in (sys.stdout, sys.stderr):
        stream.flush()
    saved = [os.dup(1), os.dup(2)]
    windows = None
    try:
        with (directory / "stdout.txt").open("x", encoding="utf-8") as out, \
                (directory / "stderr.txt").open("x", encoding="utf-8") as err:
            os.dup2(out.fileno(), 1)
            os.dup2(err.fileno(), 2)
            if os.name == "nt":
                import ctypes
                import msvcrt
                kernel = ctypes.WinDLL("kernel32", use_last_error=True)
                kernel.GetStdHandle.argtypes = [ctypes.c_ulong]
                kernel.GetStdHandle.restype = ctypes.c_void_p
                kernel.SetStdHandle.argtypes = [ctypes.c_ulong, ctypes.c_void_p]
                kernel.SetStdHandle.restype = ctypes.c_int
                windows = (kernel, kernel.GetStdHandle(-11), kernel.GetStdHandle(-12))
                if not kernel.SetStdHandle(-11, msvcrt.get_osfhandle(out.fileno())) or \
                        not kernel.SetStdHandle(-12, msvcrt.get_osfhandle(err.fileno())):
                    raise OSError("cannot establish private native child streams")
            try:
                with redirect_stdout(out), redirect_stderr(err):
                    yield
                    out.flush()
                    err.flush()
            finally:
                out.flush()
                err.flush()
                os.dup2(saved[0], 1)
                os.dup2(saved[1], 2)
                if windows is not None:
                    windows[0].SetStdHandle(-11, windows[1])
                    windows[0].SetStdHandle(-12, windows[2])
    finally:
        os.dup2(saved[0], 1)
        os.dup2(saved[1], 2)
        if windows is not None:
            windows[0].SetStdHandle(-11, windows[1])
            windows[0].SetStdHandle(-12, windows[2])
        for descriptor in saved:
            os.close(descriptor)
