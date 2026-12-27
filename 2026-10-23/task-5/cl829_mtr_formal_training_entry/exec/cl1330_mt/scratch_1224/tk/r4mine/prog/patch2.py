from pathlib import Path
p = Path(__file__).with_name('closing.py')
t = p.read_text(encoding='utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
sub("        self.now, self.here = {}, set()\n", "        self.now, self.here, self.stock = {}, set(), {}      # stock: parked files by what they hold, taken again as they are\n")
sub("""            (self.slots.back if self.now[rel] is not None else self.slots.folder_back)(self.path(rel))
            del self.now[rel]
""", """            b = self.now.pop(rel)
            if b is None:
                self.slots.folder_back(self.path(rel))
            else:
                self.slots.back(self.path(rel))
                self.stock.setdefault(b, []).append(self.slots.free.pop())
""")
sub("""                else:
                    self.slots.write(self.path(rel), b)
                self.now[rel] = b
""", """                elif self.stock.get(b):
                    os.rename(self.stock[b].pop(), self.path(rel))
                else:
                    self.slots.write(self.path(rel), b)
                self.now[rel] = b
""")
p.write_text(t, encoding='utf-8', newline='\n')
p = Path(__file__).with_name('plan.py')
t = p.read_text(encoding='utf-8')
sub("R.shuffle(grid)\nfor i, (d, s, c, v) in enumerate(grid[:n(len(grid))]):", "kept = sorted(R.sample(range(len(grid)), n(len(grid) * .5)))        # in the order of the grid: neighbours share most files\nfor i, (d, s, c, v) in ((i, grid[i]) for i in kept):")
sub("range(n(20000))", "range(n(12000))")
sub("some = R.sample(base, n(9000))\n", "some = [base[i] for i in sorted(R.sample(range(len(base)), n(5000)))]\n")
sub("        for q, p in enumerate(pick):\n", "        for q, p in [R.choice(list(enumerate(pick)))]:\n")
p.write_text(t, encoding='utf-8', newline='\n')
