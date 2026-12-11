# -*- coding: utf-8 -*-
"""One-time 241 site setup for the rerun chain's 241 profile (setup only; writes only under our 241 root).

Uploads, in one SSH call, a tar holding: site_bin/nvidia-smi (the GPU0 shim, mode 755, the exact bytes the 241
probe checks), setup/verify_roles241_v1.py, setup/role_pins241_v1.json and setup/setup241.sh; then starts
setup241.sh detached, which (1) pulls the original batch bundle a4_diagb_bundle_1109 from 243 (read-only there,
best-effort I/O class lowest level, nice 19) for the server tests, and (2) verifies every copied D0/V0 file against
its manifest, whose SHA must equal the original request's pin. Log: logs/setup241.log.
usage: python -I -B site_setup241_v1.py <label>
"""
import io
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import site241_v1 as site  # noqa: E402

PROFILE = HERE.parent / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1_241"
SETUP_SH = b"""set -eu
R=/home/thsxw/skillformer_obs_boundary_v1
E="ssh -i $HOME/.ssh/id_pull243 -o BatchMode=yes -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15"
date -u +%FT%TZ
rsync -a --rsync-path="ionice -c2 -n7 nice -n 19 rsync" -e "$E" thsxw@10.4.42.243:/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_diagb_bundle_1109 "$R/"
echo "bundle files $(ls "$R/a4_diagb_bundle_1109" | wc -l)"
date -u +%FT%TZ
nice -n 19 python3 "$R/setup/verify_roles241_v1.py" "$R" "$R/setup/role_pins241_v1.json"
date -u +%FT%TZ
echo SETUP_COMPLETE
"""


def build():
    stream = io.BytesIO()
    with tarfile.open(fileobj=stream, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for name, raw, mode in (("site_bin/nvidia-smi", (PROFILE / "site_bin_nvidia-smi.txt").read_bytes(), 0o755),
                                ("setup/verify_roles241_v1.py", (HERE / "verify_roles241_v1.py").read_bytes(), 0o644),
                                ("setup/role_pins241_v1.json", (HERE / "role_pins241_v1.json").read_bytes(), 0o644),
                                ("setup/setup241.sh", SETUP_SH, 0o644)):
            info = tarfile.TarInfo(name)
            info.size, info.mode, info.mtime = len(raw), mode, 0
            tar.addfile(info, io.BytesIO(raw))
    return stream.getvalue()


if __name__ == "__main__":
    command = ("/bin/sh -ec 'R=/home/thsxw/skillformer_obs_boundary_v1; cd $R; test ! -e site_bin; test ! -e setup; "
               "tar -xf -; sha256sum site_bin/nvidia-smi setup/*; ls -l site_bin; "
               "setsid nohup /bin/sh setup/setup241.sh > logs/setup241.log 2>&1 < /dev/null & echo started=$!'")
    code, out, err = site.call(sys.argv[1], command, build(), timeout=120)
    sys.stdout.write(out.decode("utf-8", "replace"))
    sys.stderr.write(err.decode("utf-8", "replace")[-1500:])
    raise SystemExit(0 if code == 0 else 2)
