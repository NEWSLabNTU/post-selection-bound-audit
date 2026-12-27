from pathlib import Path
s = Path("test_pos_pc.py").read_text(encoding="utf-8")
def put(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
put('OTHER = ROOT / "OTHER_RUN"\n', 'OTHER = ROOT / "OTHER_RUN"\nCARD = subprocess.run(["nvidia-smi", "--query-gpu=uuid", "--format=csv,noheader"], capture_output=True, text=True).stdout.split()[0]   # host_check.py asks the host for its cards; nothing is computed on it\n')
put('"gpu_uuid": "GPU-A"', '"gpu_uuid": CARD')
Path("test_pos_pc_r2.py").write_bytes(s.encode("utf-8"))
