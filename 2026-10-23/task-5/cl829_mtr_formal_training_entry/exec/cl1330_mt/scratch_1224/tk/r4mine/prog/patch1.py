from pathlib import Path
p = Path(__file__).with_name('closing.py')
t = p.read_text(encoding='utf-8')
old = "class Closing(lib.World):\n    now, here = {}, set()\n"
new = "class Closing(lib.World):\n    def __init__(self, *a):\n        self.now, self.here = {}, set()\n        super().__init__(*a)\n"
assert t.count(old) == 1
p.write_text(t.replace(old, new), encoding='utf-8', newline='\n')
p = Path(__file__).with_name('work_close.py')
t = p.read_text(encoding='utf-8')
assert t.count("Path(sys.argv[4])\n") == 1
p.write_text(t.replace("Path(sys.argv[4])\n", "Path(sys.argv[4]).resolve()\n"), encoding='utf-8', newline='\n')
