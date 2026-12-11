import __future__
import os
import sys
from pathlib import Path


if not hasattr(os, "setxattr"):
    def _ads_path(path, name):
        if isinstance(path, int):
            raise OSError("NTFS metadata compatibility requires a path")
        stream_name = name.decode("utf-8") if isinstance(name, bytes) else str(name)
        return f"{os.fspath(path)}:{stream_name}"

    def _setxattr(path, name, value, flags=0, *, follow_symlinks=True):
        del flags, follow_symlinks
        with open(_ads_path(path, name), "wb") as stream:
            stream.write(value)

    def _getxattr(path, name, *, follow_symlinks=True):
        del follow_symlinks
        with open(_ads_path(path, name), "rb") as stream:
            return stream.read()

    os.setxattr = _setxattr
    os.getxattr = _getxattr


helper_path = Path(__file__).resolve().parent / "library_file_transfer.py"
source = helper_path.read_text(encoding="utf-8")
code = compile(
    source,
    str(helper_path),
    "exec",
    flags=__future__.annotations.compiler_flag,
    dont_inherit=True,
)
globals_dict = {
    "__name__": "__main__",
    "__file__": str(helper_path),
    "__package__": "",
}
exec(code, globals_dict)
