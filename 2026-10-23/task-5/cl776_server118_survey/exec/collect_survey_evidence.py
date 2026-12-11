import hashlib
import json
import re
from pathlib import Path


EXEC = Path(__file__).resolve().parent
RECORDS = EXEC / "records"
rows = []


def lines(name):
    return (RECORDS / name).read_text(encoding="utf-8").splitlines()


def source(name, match, time):
    for number, line in enumerate(lines(name), 1):
        if match(line):
            rows.append(dict(property="P1", id=f"{name}:{number}", record=name, line=number, raw=line, time=time))
            return line
    raise ValueError(f"Expected source absent from {name}")


def block(contents, begin, end):
    start = next(i for i, line in enumerate(contents) if line.startswith(begin))
    stop = next(i for i in range(start + 1, len(contents)) if contents[i].startswith(end))
    return contents[start + 1:stop]


def collect_inventory():
    name = "item1_system_inventory_r2.txt"
    contents = lines(name)
    start = contents[0].split("=", 1)[1]
    prefixes = (
        "uid=", "HOME ", "QUOTA ", "CPU(s):", "Mem:", "NIC eno1 ", "NIC eno2 ",
        "gcc ", "Python ", "VERSION_COMMAND conda", "VERSION_COMMAND nvcc", "HEAD pypi", "HEAD download", "HEAD conda",
        "0, GPU-", "1, GPU-", "ABSENT /etc/auto.master",
    )
    for pattern in prefixes:
        print(source(name, lambda line: line.startswith(pattern), start))
    for pattern in ("/", "/mnt/renegade"):
        line = source(name, lambda s: bool(re.match(r"^/dev/\S+\s+ext4\s+\d+\s+\d+\s+\d+\s+\d+%\s+" + re.escape(pattern) + r"$", s)), start)
        fields = line.split()
        print(f"DISK {pattern} total_bytes={fields[2]} available_bytes={fields[4]} total_GiB={int(fields[2])/2**30:.2f} available_GiB={int(fields[4])/2**30:.2f}")
        print(source(name, lambda s: s.startswith(f"PERMISSION {pattern} "), start))
    print("GPU_COMPUTE_COUNT", sum(line.startswith("GPU_PROCESS ") for line in contents))
    print("HTTP_HEAD_RESPONSES", *(line.strip() for line in contents if line.startswith("HTTP/")), sep="\t")
    counts = block(contents, "LOGIN_COLUMNS", "SECTION software")
    for line in counts:
        if re.fullmatch(r"(?!wtmp\b)\S+ \d{2} \d+", line):
            print("LOGIN", source(name, lambda s: s == line, start))
    gpu_log = "step1_dedicated_login_20261130.txt"
    gpu_time = next(line.split("=", 1)[1] for line in lines(gpu_log) if line.startswith("GPU_OBSERVED_AT="))
    print(source(gpu_log, lambda s: "NVIDIA-SMI" in s and "CUDA UMD Version:" in s, gpu_time))


def collect_disk_walk():
    name = "item1_disk_use_r2.txt"
    contents = lines(name)
    errors = [line for line in block(contents, "BEGIN_STDERR", "END_STDERR") if line.strip()]
    if any(not line.endswith(": Permission denied") for line in errors):
        raise ValueError("Disk walk has an unclassified stderr line")
    renegade_errors = sum(bool(re.match(r"^du: cannot read directory '/mnt/renegade(?:/|')", line)) for line in errors)
    for path, denied in (("/", len(errors) - renegade_errors), ("/mnt/renegade", renegade_errors)):
        contents_block = block(contents, f"DU_BEGIN {path} TIME", f"DU_END {path} TIME")
        used_line = next(line for line in contents_block if re.fullmatch(r"\d+\s+" + re.escape(path), line) and "\t" not in line)
        total_line = next(line for line in contents_block if line.endswith("\t" + path))
        timestamp = next(line.split(" TIME ", 1)[1] for line in contents if line.startswith(f"DU_BEGIN {path} TIME"))
        for observed in (used_line, total_line):
            source(name, lambda x: x == observed, timestamp)
        disk_used, walk_used = (int(line.split()[0]) for line in (used_line, total_line))
        print(f"DU {path} used_bytes={disk_used} counted_bytes={walk_used} unaccounted_bytes={disk_used - walk_used} denied_messages={denied}")
    walk_source = (EXEC / "disk_use_118_r2.sh").read_text(encoding="utf-8")
    command = re.search(r"^\s*if (nice .+); then$", walk_source, re.MULTILINE)[1]
    rows.append(dict(property="P5", id="authorized_two_filesystem_walk", command=command, other_file_open_commands=[], columns=["directory", "bytes"]))


def collect_environment_and_mounts():
    name = "item1_mtr_environment_size_142.txt"
    time = lines(name)[0].split("=", 1)[1]
    print(source(name, lambda s: s.endswith("\t/home/thsxw/cl464/venv310"), time))
    for name in ("item2_118_lab_access.txt", *(f"item2_{host}_mount_configuration.txt" for host in (142, 243, 241))):
        time = lines(name)[0].split("=", 1)[1]
        print(name, source(name, lambda s: "nas:/ /home/aeon/nas fuse.sshfs " in s, time))
        if name.startswith("item2_118_"):
            for token in ("mode=r ", "mode=w ", "mode=x ", "NAS_NAME_SERVICE "):
                print(source(name, lambda s: token in s, time))
    home = "/home/thsxw"
    authorized = home + "/cl776_survey"
    for path in (authorized, authorized + "/cl776_route_known_hosts"):
        rows.append(dict(property="P3", id=path, path=path, allowed_root=authorized, home=home, lab_confirmed=False))


def collect_routes():
    name = "item4_118_peer_routes.txt"
    contents = lines(name)
    if contents[-1] != "ROUTE_EXIT=0":
        raise ValueError("Route command has no successful terminal record")
    chunk = bytes(2**20)
    reference = hashlib.sha256()
    for _ in range(256):
        reference.update(chunk)
    expected_hash = reference.hexdigest()
    for raw in (line for line in contents if line.startswith('{"event":')):
        event = json.loads(raw)
        if event["event"] == "flow":
            sent, received = (event["byte_counts"][field] for field in ("sender", "receiver"))
            rows.append(dict(property="P4", id=f"{event['peer']} {event['direction']} {event['streams']}/{event['index']}",
                             sender_bytes=sent[0], receiver_bytes=received[0], receiver_digest=event["stdout"].split()[0],
                             planned_bytes=256 * 2**20, reference_digest=expected_hash))
        elif event["event"] in ("batch", "connect", "reference"):
            source(name, lambda line: line == raw, event["time"])
            if event["event"] == "batch":
                print(f"RATE {event['peer']} {event['direction']} streams={event['streams']} "
                      f"MBps={event['mb_per_second']:.2f} t={event['seconds']:.3f} "
                      f"CPU118={event['local_cpu_busy_pct']:.2f}% CPUpeer={event['peer_cpu_busy_pct']:.2f}%")
            else:
                print(raw)
    print("P2 not applicable: no lab-drive throughput ran")


if __name__ == "__main__":
    collect_inventory()
    collect_disk_walk()
    collect_environment_and_mounts()
    collect_routes()
    with (RECORDS / "survey_acceptance_inputs.json").open("x", encoding="utf-8") as stream:
        json.dump(rows, stream, indent=2)
