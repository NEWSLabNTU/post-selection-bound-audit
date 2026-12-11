from pathlib import Path

S = Path(__file__).resolve().parent
path = Path(r"D:\Codex\Skillformer\aris-handoff\refine-logs\EXPERIMENT_TRACKER.md")
data = path.read_bytes().decode("utf-8")
sep = "\r\n" if "\r\n" in data else "\n"
line = (S / "log_tracker_119_check.txt").read_text(encoding="utf-8").rstrip("\n")
path.write_bytes((data.rstrip("\r\n") + sep + line + sep).encode("utf-8"))
print("tracker ok")
