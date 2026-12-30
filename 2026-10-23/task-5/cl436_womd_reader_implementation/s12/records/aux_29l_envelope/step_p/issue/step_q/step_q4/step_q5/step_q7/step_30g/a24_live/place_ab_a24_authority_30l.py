"""Local template for placement after a separate original-domain release."""

import hashlib
import json
import os
from pathlib import Path
import socket
import sys


ATTEMPT = "A24-AB-30G-01"
HOLDER_PIN = "abf6c70657a47b45ebd23f0a5a518971cc9981505fa75e28b1405eba0e6676d0"


def place_authority():
    # Local acceptance: Python syntax parses and non-Linux refuses before any
    # environment or input read. Live acceptance, under a separate release,
    # requires the original holder's fixed AUTHORITY-PLACED state.
    if sys.platform != "linux":
        raise ValueError("original-host-required")
    import pwd

    if (socket.gethostname(), pwd.getpwuid(os.geteuid()).pw_name) != (
        os.environ["A24_ORIGIN_HOST"], os.environ["A24_ORIGIN_USER"]
    ):
        raise ValueError("original-host-role")

    admin = Path(os.environ["A24_ADMIN_DIR"])
    issuer = Path(os.environ["A24_ISSUANCE_DIR"])
    program = admin / "hold_ab_a24_241.py"
    if program.resolve(strict=True) != program:
        raise ValueError("holder-path")
    software = program.read_bytes()
    if hashlib.sha256(software).hexdigest() != HOLDER_PIN:
        raise ValueError("holder-software")

    holder = {"__file__": str(program), "__name__": "a24_installed_holder"}
    exec(compile(software, "installed A24 holder", "exec"), holder)
    stage = holder["ROOT"]
    if admin != holder["HOLDER"] or issuer in (admin, stage):
        raise ValueError("issuer-or-holder-directory")
    for directory in (issuer, admin, stage):
        holder["private_directory"](directory)
    if any(os.path.lexists(path / "authority.json") for path in (admin, stage)):
        raise FileExistsError("authority-already-present")

    read = holder["guarded_read"]
    expected = read(issuer / "release.sha256").decode("ascii").strip()
    packet = read(issuer / "authority.json")
    if not holder["HEX"].fullmatch(expected) or holder["digest"](packet) != expected:
        raise ValueError("issued-authority-binding")
    scope = json.loads(packet)
    if (scope.get("attempt"), scope.get("release_ref"), scope.get("purpose")) != (
        ATTEMPT, ATTEMPT, "CL436-A24-AutoBot"
    ):
        raise ValueError("issued-authority-scope")

    holder["write_new"](admin / "authority.json", packet)
    if holder["main"](["place", expected]) != "AUTHORITY-PLACED":
        raise ValueError("placement-unobserved")


if __name__ == "__main__":
    try:
        place_authority()
    except BaseException:
        print(f"{ATTEMPT} HELD")
        raise SystemExit(1) from None
    print(f"{ATTEMPT} AUTHORITY-PLACED")
