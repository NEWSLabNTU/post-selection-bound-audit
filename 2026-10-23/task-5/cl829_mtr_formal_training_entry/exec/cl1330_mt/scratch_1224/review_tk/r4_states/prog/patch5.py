from pathlib import Path
p = Path(__file__).with_name('live.py')
t = p.read_text(encoding='utf-8')
for a, b in (("            self.answers.append('died')\n", "            self.answers.append(('died', self.k))\n"), ("        self.answers.append(want)\n", "        self.answers.append((want, self.k))\n"),
             ("        for p, a in zip(self.admin('HOLD_*'), self.answers):\n", "        for p, (a, given) in zip(self.admin('HOLD_*'), self.answers):\n"), ("records=f.get('records'), answer=a))", "records=f.get('records'), answer=a, given=given))")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8', newline='\n')
