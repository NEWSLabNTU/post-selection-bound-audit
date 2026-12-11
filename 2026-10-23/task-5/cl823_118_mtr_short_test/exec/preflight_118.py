import json
import os
import pwd
import shutil
import subprocess
from datetime import datetime
from pathlib import Path


PARENT = Path("/home/thsxw/cl820")
TASK = PARENT / "cl823"
MOUNT = Path("/home/thsxw/labdrive_home")
DATA = MOUNT / "cl820_sample1024"
SOURCE = "thsxw@140.112.28.100:/home"


def nv(*args):
    proc = subprocess.run(["nvidia-smi", *args, "--format=csv,noheader,nounits"],
                          text=True, capture_output=True, timeout=12, check=True)
    if proc.stderr.strip():
        raise ValueError("nvidia-smi reported diagnostics")
    return [tuple(field.strip() for field in line.split(",")) for line in proc.stdout.splitlines() if line.strip()]


def main():
    if (os.uname().nodename != "newslab-118-server" or pwd.getpwuid(os.geteuid()).pw_name != "thsxw"
            or PARENT.resolve(strict=True) != PARENT or PARENT.stat().st_uid != os.geteuid()):
        raise ValueError("118 host, account or task parent differs")
    cards = []
    for row in nv("--query-gpu=index,uuid,name,compute_cap,memory.total,memory.used,pci.bus_id,driver_version"):
        names = ("index", "uuid", "name", "compute_cap", "total_mib", "used_mib", "bus", "driver")
        card = dict(zip(names, row))
        if len(row) != len(names):
            raise ValueError("GPU query columns differ")
        for key in ("index", "total_mib", "used_mib"):
            card[key] = int(card[key])
        cards.append(card)
    if [card["index"] for card in cards] != [0, 1] or any(
            card["name"] != "NVIDIA GeForce RTX 4090" or card["compute_cap"] != "8.9" for card in cards):
        raise ValueError("118's RTX 4090 inventory differs")
    apps = nv("--query-compute-apps=gpu_uuid,pid,used_gpu_memory")
    occupied = {row[0] for row in apps}
    candidates = [card for card in cards if card["uuid"] not in occupied]
    chosen = min(candidates, key=lambda card: (card["used_mib"], card["index"]), default=None)

    mounting = []
    for line in Path("/proc/self/mountinfo").read_text().splitlines():
        before, after = line.split(" - ", 1)
        fields, filesystem = before.split(), after.split()
        if fields[4] == str(MOUNT) and filesystem[:2] == ["fuse.sshfs", SOURCE]:
            if f"user_id={os.geteuid()}" in filesystem[2].split(","):
                mounting.append({"id": fields[0], "type": filesystem[0], "source": filesystem[1]})
    if len(mounting) != 1 or DATA.resolve(strict=True) != DATA:
        raise ValueError("Approved lab drive mount unavailable")
    good = json.loads((PARENT / "input_bindings.json").read_text())
    bindings = good["binding"]
    if set(bindings) != {"0.h5", "file_list.pkl"} or good["readbacks"].get(str(DATA)) != bindings:
        raise ValueError("CL820 lab readback binding differs")
    sizes = {name: (DATA / name).stat().st_size for name in bindings}
    if sizes != {key: item["bytes"] for key, item in bindings.items()}:
        raise ValueError("Current lab input sizes differ")
    try:
        TASK.lstat()
    except FileNotFoundError:
        task_absent = True
    else:
        task_absent = False
    setup = json.loads((PARENT / "setup_complete.json").read_text())
    python = PARENT / "venv/bin/python"
    if not os.access(python, os.X_OK):
        raise ValueError("CL820 Python environment unavailable")
    mem = next(int(line.split()[1]) * 1024 for line in Path("/proc/meminfo").read_text().splitlines()
               if line.startswith("MemAvailable:"))
    tools = {name: shutil.which(name) for name in ("g++", "nvcc", "ninja", "dpkg-deb", "curl", "readelf")}
    print(json.dumps({
        "event": "preflight", "time": datetime.now().astimezone().isoformat(), "host": os.uname().nodename,
        "uid": os.geteuid(), "cards": cards, "compute_apps": apps, "selected": chosen, "task_absent": task_absent,
        "mount": mounting[0], "sizes": sizes,
        "runtime": {key: setup[key] for key in ("python", "torch", "h5py", "source_files")},
        "mem_available": mem, "shm_available": shutil.disk_usage("/dev/shm").free,
        "local_available": shutil.disk_usage(PARENT).free, "tools": tools,
        "local_cuda_nvcc": {name: (Path(name) / "bin/nvcc").is_file() for name in ("/usr/local/cuda", "/usr/local/cuda-12.8")},
    }, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
