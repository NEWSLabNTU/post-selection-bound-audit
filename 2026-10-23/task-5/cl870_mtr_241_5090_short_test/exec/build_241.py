import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

root = Path("/home/thsxw/cl870_mtr_5090_short")
old = Path("/home/thsxw/cl722_supp04_20261129")
runtime = Path("/mnt/evo/thsxw/unitraj_av2_v1")
native = runtime / "env/miniforge3/envs/unitraj_cu128/bin/python"
cuda = Path("/usr/local/cuda-12.8")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(*command, cwd=root):
    cmd = ["nice", "-n", "19", *map(str, command)]
    print("CL870_COMMAND", json.dumps({"argv": cmd, "cwd": str(cwd)}), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def transfer(source, target):
    if source.resolve(strict=True) != source or not source.is_file():
        raise ValueError(f"Unexpected source path {source}")
    target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with source.open("rb") as inp, target.open("xb") as out:
        shutil.copyfileobj(inp, out)
    first, second = sha(source), sha(target)
    print("CL870_COPY", source, target, first, second, flush=True)
    if first != second:
        raise ValueError("Source copy changed")
    return first


def main():
    os.umask(0o077)
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    root.mkdir(mode=0o700)
    for directory in ("tmp", "cache"):
        (root / directory).mkdir(mode=0o700)
    for key in ("TMPDIR", "TMP", "TEMP"):
        os.environ[key] = str(root / "tmp")
    for key in ("XDG_CACHE_HOME", "XDG_CONFIG_HOME", "XDG_DATA_HOME", "MPLCONFIGDIR", "TORCH_EXTENSIONS_DIR"):
        os.environ[key] = str(root / "cache")
    os.environ.update(CUDA_HOME=str(cuda), TORCH_CUDA_ARCH_LIST="12.0", MAX_JOBS="2",
                      CUDA_CACHE_DISABLE="1", PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1",
                      OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", WANDB_MODE="disabled")
    os.environ["PATH"] = str(cuda / "bin") + ":" + os.environ["PATH"]
    src = old / "src"
    base = "unitraj/configs/config.yaml"
    method = "unitraj/configs/method/MTR.yaml"
    import re
    anchor = re.search(r"INTENTION_POINTS_FILE:\s*['\"]([a-zA-Z0-9_./-]+)['\"]",
                       (src / method).read_text())[1]
    reference = ["setup.py", base, method, "unitraj/" + anchor]
    reference += [p.relative_to(src).as_posix() for p in (src / "unitraj").rglob("*.py")
                  if "__pycache__" not in p.parts]
    for operator in ("attention", "knn"):
        ops = src / "unitraj/models/mtr/ops" / operator / "src"
        reference += [p.relative_to(src).as_posix() for p in ops.iterdir()
                      if p.suffix in (".h", ".hpp", ".cuh", ".cpp", ".cu")]
    copies = {}
    for rel in sorted(set(reference)):
        if ".." in Path(rel).parts:
            raise ValueError("Source path outside copied project")
        copies["src/" + rel] = transfer(src / rel, root / "src" / rel)
    for name in ("trial_data.py", "trial_train_r5.py", "trial_stats.py", "trial_import_route_r4.py", "mtr_read_config.json"):
        copies[name] = transfer(old / name, root / name)
    run(cuda / "bin/nvcc", "--version")
    run(native, "-I", "-B", "-m", "venv", "--without-pip", root / "venv")
    python = root / "venv/bin/python"
    private_site = root / "venv/lib/python3.10/site-packages/runtime_read_only.pth"
    paths = [native.parent.parent / "lib/python3.10/site-packages", runtime / "repos/MetaDrive", runtime / "repos/ScenarioNet"]
    with private_site.open("x") as out:
        out.write("\n".join(map(str, paths)) + "\n")
    run(python, "-I", "-B", "setup.py", "build_ext", "--inplace", "--force", cwd=root / "src")
    compiled = {}
    for op in ("knn", "attention"):
        target, = (root / "src/unitraj/models/mtr/ops" / op).glob(op + "_cuda*.so")
        seen = subprocess.check_output([cuda / "bin/cuobjdump", "--list-elf", target], text=True)
        print("CL870_CUBINS", op, json.dumps(seen), flush=True)
        if "sm_120" not in seen:
            raise ValueError("Expected native sm_120 cubin")
        compiled[target.relative_to(root).as_posix()] = sha(target)
    run(python, "-I", "-B", "-c", '''
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
from trial_import_route_r4 import install_route_packages
install_route_packages(Path.cwd()/'src')
from unitraj.models.mtr.MTR import MotionTransformer
from unitraj.models.mtr.ops.attention import attention_cuda
from unitraj.models.mtr.ops.knn import knn_cuda
import torch, h5py, pytorch_lightning
print("CL870_RUNTIME", torch.__version__, h5py.__version__, pytorch_lightning.__version__, torch.cuda.device_count())
assert torch.cuda.device_count() == 0
''')
    for rel, digest in copies.items():
        if sha(root / rel) != digest:
            raise ValueError(f"Source changed during build: {rel}")
    output = {"source": copies, "compiled": compiled, "arch": "sm_120"}
    with (root / "build.json").open("x") as out:
        json.dump(output, out, sort_keys=True)
    print("CL870_BUILD", sha(root / "build.json"), json.dumps(output, sort_keys=True))


if __name__ == "__main__":
    main()
