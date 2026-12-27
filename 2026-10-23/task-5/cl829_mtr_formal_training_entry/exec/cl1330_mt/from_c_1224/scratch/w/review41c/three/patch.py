from pathlib import Path
p = Path(__file__).with_name('rep') / 'code/seed41.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("        self.notes = 0\n", "        self.notes, self.owed = 0, None\n")
sub("""        self.notes += 1
        try:
            c.whole(self.r.path('STATE', self.seed, self.notes), wire(self.state(out)))
        except OSError:                                  # no room: the process still has it all
            pass
""", """        self.notes, self.owed = self.notes + 1, None
        try:
            c.whole(self.r.path('STATE', self.seed, self.notes), wire(self.state(out)))
        except OSError:                                  # no room: wait() tries it again beside HOLD
            self.owed = out
""")
sub("""            if not kept and time.time() - tried > 60:    # a full disk must not end the wait, nor fill with parts of this file
                tried = time.time()
                try:
""", """            if (not kept or self.owed is not None) and time.time() - tried > 60:    # a full disk must not end the wait, nor fill with parts of this file
                tried = time.time()
                if self.owed is not None:
                    self.note(self.owed)
                try:
""")
sub("""C='sealed' if 'C' in out.receipts else 'absent')
""", """C='sealed' if 'C' in out.receipts else 'absent')
        self.note(out)
""")
sub("""                tries += 1
                if staged.unfinished(out) and tries >= BY_ITSELF:
                    self.note(out)
""", """                tries += 1
                self.note(out)
                if staged.unfinished(out) and tries >= BY_ITSELF:
""")
sub("""            except OSError as e:
                self.wait('receipt_not_written'""", """            except OSError as e:
                if self.r.path('HANDED', self.seed).exists():        # renamed, only the sync of the folder failed
                    break
                self.wait('receipt_not_written'""")
p.write_text(t, 'utf-8', newline='\n')
