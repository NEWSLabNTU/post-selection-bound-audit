from pathlib import Path
p = Path("pos_queue.py"); s = p.read_text(encoding="utf-8")
def put(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
put("import zero_queue as Q\n", "sys.path.insert(0, str(Path(__file__).resolve().parent))   # -I leaves the folder of the program out\nimport zero_queue as Q\n")
put('if __name__ == "__main__":\n    sys.path.insert(0, str(Path(__file__).resolve().parent))\n', 'if __name__ == "__main__":\n')
put('        self.verify("check_verify", ', '        if not (seg / "SEG_VERIFIED.json").is_file():\n            self.verify("check_verify", ')
p.write_bytes(s.encode("utf-8"))
