from pathlib import Path
p = Path(__file__).with_name('common_odd.py')
t = p.read_text('utf-8')
a = "scene = pickle.loads(Path(self.d['locators'][sid]['path']).read_bytes())"
assert t.count(a) == 1
p.write_text(t.replace(a, "scene = L.Scene(io.BytesIO(Path(self.d['locators'][sid]['path']).read_bytes())).load()      # 241 had metadrive"), 'utf-8')
