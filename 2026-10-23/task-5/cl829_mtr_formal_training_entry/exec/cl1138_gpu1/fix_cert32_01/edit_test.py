from pathlib import Path
p = Path("test_real_argv_pc.py"); s = p.read_bytes().decode("utf-8")
old = "    def free_mib(self):\n        return 20000\n\n    def log(self, *a):\n        self.lines.append"
new = "    def free_mib(self):\n        return 20000\n\n    def env(self, seed, extra):   # Windows only: nvidia-smi gives nothing without the system's own variables; those of the queue stay as they are\n        return {**{k: v for k, v in os.environ.items() if not k.upper().startswith((\"PYTHON\", \"CUDA\", \"CURVE\"))}, **super().env(seed, extra)}\n\n    def log(self, *a):\n        self.lines.append"
assert s.count(old) == 1
s = s.replace(old, new).replace("import json\nimport shutil\n", "import json\nimport os\nimport shutil\n", 1)
p.write_bytes(s.encode("utf-8")); print("edited")
