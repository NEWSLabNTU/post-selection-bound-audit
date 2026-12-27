"""Own draft, before any run: the last marker DONE has the same name as the folder done/ where case is not told apart (the PC), so its test could not tell. It is now called FINISHED_36."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]
for f, a, b, n in (('code/main_job.sh', '> "$J/DONE"', '> "$J/FINISHED_36"', 1), ('tools/test_main_job.py', "'J/DONE'", "'J/FINISHED_36'", 2)):
    p = H / f; t = p.read_text(encoding='utf-8'); assert t.count(a) == n, (f, t.count(a)); p.write_bytes(t.replace(a, b).encode())
