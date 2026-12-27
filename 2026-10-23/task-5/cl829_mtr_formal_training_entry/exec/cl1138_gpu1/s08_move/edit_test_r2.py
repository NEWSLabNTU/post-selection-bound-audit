from pathlib import Path
H = Path(__file__).resolve().parent
t = (H / "test_s08_run_pc.py").read_bytes().decode()
for old, new in (('def run(name, doc, fault="none", late=0, limit=60):', 'def run(name, doc, fault="none", late=False, limit=60):'),
                 ('"""doc: what is put into ROWS_S08.json (None: no file comes)"""', '"""doc: what is put into ROWS_S08.json (None: no file comes); late: only after the run said that it waits for rows"""'),
                 ("t = threading.Thread(target=lambda: (time.sleep(late), put()))\n    t.start()", "def later():\n        while late and not any(x.startswith(\"S08_WAITS_FOR_ROWS\") for x in Host.lines):\n            time.sleep(.2)\n        put()\n    t = threading.Thread(target=later)\n    t.start()"),
                 ("doc(ROWS[1:]), late=8)", "doc(ROWS[1:]), late=True)")):
    assert t.count(old) == 1, old
    t = t.replace(old, new)
(H / "test_s08_run_pc_r2.py").write_bytes(t.encode())
