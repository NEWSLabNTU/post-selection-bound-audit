"""Edits from chain_r1 to chain_r2 (release 5f4bbc7c: both ledgers of seed 06 run on GPU1 by chain_prod.sh; GPU0 goes from K4 to the noise).  Each old text must occur once.
usage: python -B edit_r2.py"""
from pathlib import Path

H = Path(__file__).resolve().parent


def edit(name, pairs):
    p = H / name
    t = p.read_text(encoding='utf-8')
    for a, b in pairs:
        if t.count(a) != 1:
            raise SystemExit('%s: %d times %r' % (name, t.count(a), a[:70]))
        t = t.replace(a, b)
    p.write_bytes(t.encode('utf-8'))


edit('tools/chain118.py', [
    (' command  a CPU program; PASS is exit 0\n', ' command  a CPU program; PASS is exit 0\n external a job that another released chain runs (r2): no lane starts it; it has passed when that chain wrote exit code 0 for it, failed at any other code\n'),
    ("        done = {t['name']: self.record(t['name'] + '.done.json') for t in self.q['tasks']}\n",
     "        done = {t['name']: self.outside(t) if t['kind'] == 'external' else self.record(t['name'] + '.done.json') for t in self.q['tasks']}\n"),
    ("more = {t['name'] for t in self.q['tasks'] if not done[t['name']]", "more = {t['name'] for t in self.q['tasks'] if t['kind'] != 'external' and not done[t['name']]"),
    ("    # ---- choice ----", "    def outside(self, t):\n        p = Path(t['exit_code_file'])\n        text = p.read_text(encoding='utf-8').strip() if p.is_file() else ''\n        return {'pass': text == '0', 'exit_code': text} if text else None\n\n    # ---- choice ----"),
])
edit('make_queue_s06.py', [
    ("Q = P + '/chain_r1'", "Q = P + '/chain_r2'"),
    ('"""Jobs and queue of seed 06 for both cards of 118.', '"""r2 (release 5f4bbc7c): the formal and the certificate ledger are run by the released chain_prod.sh on GPU1; this queue waits for their exit codes.  Jobs and queue of seed 06 for both cards of 118.'),
    ("Job files: the two released-for-GPU1 candidates of jobs/prod_s06_gpu1 byte for byte; the certificate for GPU0 and the six noise ledgers for either card are made from the\naccepted check jobs of that card, changing only the fields listed in CHANGED.",
     "Job files: the six noise ledgers for either card are made from the accepted check job of that card, changing only the fields listed in CHANGED."),
    ("H.parent, H.parent.parent / 'mtr_noise_20261212'", "H.parent, H.parent.parent / 'mtr_noise_20261212'  # noqa"),
])
t = (H / 'make_queue_s06.py').read_text(encoding='utf-8')
a, b = t.index('# ---- double precision verdicts'), t.index('# ---- noise: registered')
new = '''# ---- the two released ledgers (external) and K4


def ledger(task, out, variants):
    tasks.append({'name': task, 'kind': 'ledger', 'on': variants})
    outs[task] = (out, [v['job_sha256'] for v in variants.values()])


for task, file in (('formal_s06', 'prod_formal_s06'), ('certificate_s06', 'prod_certificate_s06')):
    data = (PD / 'jobs/prod_s06_gpu1' / (file + '.json')).read_bytes()
    tasks.append({'name': task, 'kind': 'external', 'on': {}, 'exit_code_file': '%s/log/prod_s06_gpu1/%s.rc' % (P, file)})
    outs[task] = (json.loads(data)['out'], [sha(data)])
tasks.append({'name': 'k4_two_cards', 'kind': 'checks', 'on': {'gpu0': {'needs': [], 'after_receipt': {'path': DENSE, 'fields': {'exit_code': 0, 'epoch': 30, 'adam_max_step': 727320}},
              'cmd': ['bash', P + '/tools/chain_checks.sh', 'checks_gpu0'], 'comparisons': ['%s/log/checks_gpu0/cmp/%s.json' % (P, k) for k in ('K4f', 'K4c')], 'actions': 18832}}})

'''
t = t[:a] + new + t[b:]
x = "needs + (['k4_two_cards'] if card == 'gpu0' else []))"
assert t.count(x) == 1
t = t.replace(x, "needs + (['k4_two_cards'] if card == 'gpu0' else ['certificate_s06']))")
(H / 'make_queue_s06.py').write_bytes(t.encode('utf-8'))
edit('make_deploy.py', [("'/chain_r1')", "'/chain_r2')"), ('final: to chain_r1', 'final: to chain_r2'),
                        ("'mkdir -p %s/mtr_formal/nuplan/ledgers_4090_20261212 %s/mtr_formal/nuplan/noise_4090_20261212' % (LAB, LAB)", "'mkdir -p %s/mtr_formal/nuplan/noise_4090_20261212' % LAB")])
print('EDITED')
