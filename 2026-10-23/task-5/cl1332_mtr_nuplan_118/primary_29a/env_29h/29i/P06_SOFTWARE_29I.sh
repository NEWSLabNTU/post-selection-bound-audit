nvidia-smi --help >/dev/null 2>&1 || exit $?
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -X utf8 -c '
import hashlib, importlib, json, os, stat, sys, sysconfig
from pathlib import Path

python = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10"
bundle = "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01"
members = ("scoring_entries.py", "access_io.py", "f3_inputs.py", "mtr_binding.py",
           "preconditions.py", "order_gate.py", "packing_gate.py", "registered_scores.py",
           "wfledger/__init__.py", "wfledger/scoring.py", "wfledger/storage.py",
           "wfledger/history.py", "wfledger/ledger.py", "wfledger/radii.py", "wfledger/packing.py")

def position():
    flags = os.O_DIRECTORY | os.O_PATH | os.O_NOFOLLOW | os.O_CLOEXEC
    fd = os.open("/", flags)
    missing = "BUNDLE_MISSING"
    try:
        for part in bundle.split("/")[1:]:
            sub = os.open(part, flags, dir_fd=fd)
            os.close(fd)
            fd = sub
        missing = "PACKAGE_INCOMPLETE"
        for name in members:
            parent, _, leaf = name.rpartition("/")
            handle = os.open(parent, flags, dir_fd=fd) if parent else fd
            try:
                if not stat.S_ISREG(os.stat(leaf, dir_fd=handle, follow_symlinks=False).st_mode):
                    return "HOLD"
            finally:
                if handle != fd:
                    os.close(handle)
        return "POSITIONS_ONLY"
    except FileNotFoundError:
        return missing
    except OSError:
        return "HOLD"
    finally:
        os.close(fd)

def identity(path, version):
    real = Path(path).resolve(strict=True)
    if not version or not real.is_file():
        raise ValueError()
    return dict(path=str(path), real=str(real), version=version,
                sha256=hashlib.sha256(real.read_bytes()).hexdigest())

def library(name, base):
    entry = base / name / "__init__.py"
    if entry.resolve(strict=True) != entry or not entry.is_file():
        raise ValueError()
    try:
        obj = importlib.import_module(name)
    except Exception:
        raise ValueError() from None
    if obj.__file__ != str(entry):
        raise ValueError()
    return identity(entry, obj.__version__)

if sys.platform != "linux" or sys.executable != python:
    raise SystemExit(9)
result = dict(kind="software_status", origin="P06_29I_241_SOFTWARE_118", position=position())
result["python"] = identity(sys.executable, sys.version.split()[0])
base = Path(sysconfig.get_path("purelib"))
if base.parent.parent.parent != Path(python).parent.parent or base.resolve(strict=True) != base:
    raise SystemExit(10)
sys.path.append(str(base))
for name in ("numpy", "h5py"):
    try:
        result[name] = library(name, base)
    except FileNotFoundError:
        result[name] = "MISSING"
    except Exception:
        result[name] = "HOLD"
sys.stdout.buffer.write((json.dumps(result, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)+"\n").encode("utf-8"))
'
