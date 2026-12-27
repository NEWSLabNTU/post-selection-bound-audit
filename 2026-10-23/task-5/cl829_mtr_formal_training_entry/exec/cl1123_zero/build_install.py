"""On the PC: writes the installers of 139 and 133 from a folder made by build_packages.py.   usage: python -I -B build_install.py BUILD_DIR
Each installer refuses when one of its new folders exists, unpacks, checks every digest and starts one detached CPU job at nice 19: preflight.py of each seed, and the
card's name as the programs read it. On 139 the job also builds links_06, the layout of 241 (a runtime folder made of links only), and runs the preflight of
seed 06 in it. Starts no queue, no forward pass on a card."""
import base64
import hashlib
import sys
from pathlib import Path

O = Path(sys.argv[1])
N, W = "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205", "/mnt/wd/thsxw"
HOST = {"139": {"pkg": W + "/thsxw_mtr_womd06_139_zero_20261214/pkg", "gpu": "GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6", "run": W + "/thsxw_mtr_womd%s_139_curves_20261212", "space": (W, 600),
                "new": ["%s/thsxw_mtr_womd%s_139_%s_20261214" % (W, s, k) for s in ("07", "08") for k in ("zero", "order", "ordercert")] + [W + "/thsxw_mtr_womd06_139_zero_20261214"]},
        "133": {"pkg": N + "/s06_noise_zero_20261214/pkg", "gpu": "GPU-d009f623-6933-aef3-659f-46d609b322b8", "run": "/var/tmp/thsxw_mtr_womd%s_133_curves_20261212", "space": (N, 1000),
                "new": ["%s/s%s_%s_20261214" % (N, s, k) for s in ("07", "08") for k in ("noise_zero", "order", "ordercert")] + [N + "/s06_noise_zero_20261214"]}}
LINKS = r'''
L=@PKG@/../links_06; D=@RUN06@; mkdir "$L" "$L/shared" "$L/shared/repos"
for p in "$D"/*; do case "${p##*/}" in shared|logs|reg_*|zero_*|amp*|n2*) ;; *) ln -s "$p" "$L/${p##*/}";; esac; done
for p in "$D"/shared/*; do [ "${p##*/}" = repos ] || ln -s "$p" "$L/shared/${p##*/}"; done
for p in "$D"/shared/repos/*; do ln -s "$p" "$L/shared/repos/${p##*/}"; done
one 06 "$L" links'''
for h, c in HOST.items():
    listing = hashlib.sha256((O / ("pkg_%s/PACKAGE_SHA256.txt" % h)).read_bytes()).hexdigest()
    text = r'''set -eu
# CL1123, CL1124, CL1132, CL1133 on @H@: package and CPU preflight (build_install.py). No queue, no pass on a card.
umask 077
for d in @NEW@; do [ ! -e "$d" ] || { echo "REFUSED exists $d"; exit 3; }; done
[ "$(df -BG --output=avail @VOL@ | tail -n 1 | tr -dc 0-9)" -ge @GB@ ] || { echo REFUSED space; exit 3; }
mkdir @NEW@; mkdir @PKG@; cd @PKG@; base64 -d <<'PKG' | tar --no-same-owner --no-same-permissions -xJf -
@B64@PKG
[ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = "@SHA@" ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo "PACKAGE_OK @H@ $(date -Iseconds)"
cat > install_job.sh <<'JOB'
one() { d=$2; cd "$d" || return; PYTHONPATH="@PKG@:$d/shared/code/derived:$d/shared/repos/MetaDrive:$d/shared/repos/ScenarioNet:$d/tools" CURVE_SEED=$1 CUDA_VISIBLE_DEVICES=$4 CUBLAS_WORKSPACE_CONFIG=:4096:8 \
  CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  runtime/bin/python -B @PKG@/$5 $6 $7 $8 2>&1 | grep -v Warning; echo "RC ${PIPESTATUS[0]} $5 seed $1 $3 $(date -Iseconds)"; }
pre() { mkdir "@PKG@/../preflight_$1$3"; one "$1" "$2" "$3" "" preflight.py "$2" "@N@/s$1_ordercert_20261214/ref_cert" "@PKG@/../preflight_$1$3"; }
echo "JOB_START $(date -Iseconds)"@LINKS@
pre 07 @RUN07@ ""; pre 08 @RUN08@ ""; one 07 @RUN07@ "" @GPU@ card_check.py; echo "JOB_DONE $(date -Iseconds)"
JOB
nohup setsid nice -n 19 ionice -c 3 bash install_job.sh > install_job.log 2>&1 < /dev/null &
sleep 2; cat install_job.log; echo "INSTALL_SENT $(date -Iseconds)"
'''
    links = LINKS.replace('one 06 "$L" links', 'pre 06 "$L" _links') if h == "139" else ""
    for k, v in (("@LINKS@", links), ("@NEW@", " ".join(c["new"])), ("@VOL@", c["space"][0]), ("@GB@", str(c["space"][1])), ("@B64@", base64.encodebytes((O / ("pkg_%s.tar.xz" % h)).read_bytes()).decode()), ("@SHA@", listing),
                 ("@RUN06@", c["run"] % "06"), ("@RUN07@", c["run"] % "07"), ("@RUN08@", c["run"] % "08"), ("@GPU@", c["gpu"]), ("@PKG@", c["pkg"]), ("@N@", N), ("@H@", h)):
        text = text.replace(k, v)
    (O / ("send_%s_install.sh" % h)).write_bytes(text.encode())
    print("INSTALLER", h, hashlib.sha256(text.encode()).hexdigest(), len(text))
