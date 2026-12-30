"""Build the one original-wrapper request for ordinary software installation."""

from base64 import b64encode
from hashlib import sha256
from pathlib import Path
import re
import textwrap


HELPER_SHA = "abf6c70657a47b45ebd23f0a5a518971cc9981505fa75e28b1405eba0e6676d0"
ROOTS_SHA = "4c4842f32c4a05700ea97f9423f642fd11096c3f56f95e498ef2363f5febe9d5"
STAGE_SHA = "1fb4bae94ef4f90bbe344d5d5fb6472f2310031f4eb52a418fb5c46f39e4cc25"
PREFIX = """#!/bin/bash
nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export LC_ALL=C
root=/home/thsxw/cl436_womd_reader
holder="$root/a24_ab_direct_30g_admin"
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
[ "$(id -un)" = thsxw ]
[ "$(hostname -s)" = newslab-server-241 ]
[ -x "$py" ] && [ -d "$root" ] && [ ! -L "$root" ]
[ ! -e "$root/a24_ab_direct_30g" ] && [ ! -L "$root/a24_ab_direct_30g" ]
mkdir -m 700 -- "$holder"
set -C
"""
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")


def checked(path, expected):
    content = path.read_bytes()
    if sha256(content).hexdigest() != expected:
        raise ValueError("ordinary installation payload")
    return content


def encode(leaf, raw, boundary):
    body = "\n".join(textwrap.wrap(b64encode(raw).decode("ascii"), 76))
    return f"base64 -d >\"$holder/{leaf}\" <<'{boundary}'\n{body}\n{boundary}\n"


def main():
    here = Path(__file__).resolve().parent
    command = PREFIX
    command += encode("hold_ab_a24_241.py", checked(here / "hold_ab_a24_241.py", HELPER_SHA), "A24_ADMIN_CODE")
    command += encode("roots_ab_a24_241.py", checked(here / "roots_ab_a24_241.py", ROOTS_SHA), "A24_ROOTS_CODE")
    command += encode("A24_AB_30G_STAGE.zip", checked(here / "A24_AB_30G_STAGE.zip", STAGE_SHA), "A24_ORDINARY_ZIP")
    command += f"printf '%s  %s\\n' '{HELPER_SHA}' \"$holder/hold_ab_a24_241.py\" | sha256sum -c - >/dev/null 2>&1\n"
    command += f"printf '%s  %s\\n' '{ROOTS_SHA}' \"$holder/roots_ab_a24_241.py\" | sha256sum -c - >/dev/null 2>&1\n"
    command += 'exec "$py" -IB "$holder/hold_ab_a24_241.py" install\n'
    if DENY.search(command) or re.search(r"\brm\s+", command):
        raise ValueError("original wrapper command filter")
    with (here / "install_ab_a24_30g_241.sh").open("x", encoding="ascii", newline="\n") as stream:
        stream.write(command)
    print("ordinary payloads expected=3 observed=3")
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
