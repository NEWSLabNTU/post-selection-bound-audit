"""The edits that let one ledger job of ledger_4090_s07_pc.py run on both cards of 118 (imported by make_seed_r4.py; no use on its own).
A job may name a second card.  Its worker processes take windows from the same shared list; the ledger stays one job, one header, one list.
Without "second_card" in the job and without --second-increment-mib the program does what it did before."""

EDITS = [
    ("supervise --job JOB.json --job-sha256 H --gpu-increment-mib M   starts",
     "supervise --job JOB.json --job-sha256 H --gpu-increment-mib M [--second-increment-mib N]   starts"),
    ("Exit: 0 complete; 2 refused;",
     "second_card (optional, {gpu_uuid, formal_config, formal_config_sha256, workers}): with N > 0 and N MiB free there, further workers run on that card; else the job runs on one card.\n"
     "Exit: 0 complete; 2 refused;"),
    ("            raise SystemExit('REFUSED: no release file naming this job')\n    return job\n",
     "            raise SystemExit('REFUSED: no release file naming this job')\n"
     "    if 'second_card' in job:\n"
     "        s = job['second_card']\n"
     "        if job['kind'] != 'ledger' or set(s) != {'gpu_uuid', 'formal_config', 'formal_config_sha256', 'workers'} or s['gpu_uuid'] == job['gpu_uuid'] or type(s['workers']) is not int or s['workers'] < 1:\n"
     "            raise SystemExit('REFUSED: second card')\n"
     "    return job\n\n\n"
     "def job_on(job, index):\n"
     "    \"\"\"The job as worker number index sees it: workers from job['workers'] on belong to the second card.\"\"\"\n"
     "    s = job.get('second_card')\n"
     "    return dict(job, **{k: s[k] for k in ('gpu_uuid', 'formal_config', 'formal_config_sha256')}) if s and index >= job['workers'] else job\n\n\n"
     "def same_model(ready, job):\n"
     "    \"\"\"All workers hold the same model under the same flags.  The three identity fields that name the card are compared with the card's own plan instead.\"\"\"\n"
     "    def bare(r):\n"
     "        i = dict(r['identity'])\n"
     "        i.pop('formal_config', None)\n"
     "        i.pop('formal_config_sha256', None)\n"
     "        if isinstance(i.get('required_process_env'), dict):\n"
     "            i['required_process_env'] = {k: v for k, v in i['required_process_env'].items() if k != 'CUDA_VISIBLE_DEVICES'}\n"
     "        return i\n"
     "    if any(bare(r) != bare(ready[0]) or r['flags'] != ready[0]['flags'] for r in ready):\n"
     "        return False\n"
     "    if job['mode'] != 'real':\n"
     "        return True\n"
     "    plan = [(job_on(job, r['index']), r['identity']) for r in ready]\n"
     "    return all(i['formal_config'] == j['formal_config'] and i['formal_config_sha256'] == j['formal_config_sha256'] and i['required_process_env']['CUDA_VISIBLE_DEVICES'] == j['gpu_uuid'] for j, i in plan)\n"),
    ("    job = load_job(a.job, a.job_sha256)\n    ctl = Path(job['ctl'])\n", "    job = job_on(load_job(a.job, a.job_sha256), a.index)\n    ctl = Path(job['ctl'])\n"),
    ("{'index': a.index, 'pid': os.getpid(), 'flags': flags,", "{'index': a.index, 'pid': os.getpid(), 'card': os.environ.get('CUDA_VISIBLE_DEVICES'), 'flags': flags,"),
    ("    card = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'\n", "    cards = {'GPU-24d17003-cd42-7adc-fa80-2da689e6f151': '0', 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8': '1'}\n    card = job['gpu_uuid']\n"),
    ("or job['gpu_uuid'] != card or job['gpu_name'] != name:\n        return False, 'outside 118 GPU1 s07 binding'", "or card not in cards or job['gpu_name'] != name:\n        return False, 'outside 118 s07 binding'"),
    ("row[:3] != ['1', card, name]", "row[:3] != [cards[card], card, name]"),
    ("        if not free:\n            return 4\n",
     "        if not free:\n            return 4\n"
     "    second = job.get('second_card') and a.second_increment_mib\n"
     "    if second and job['mode'] == 'real':\n"
     "        second, note = card_free(job_on(job, job['workers']), a.second_increment_mib)\n"
     "        print(json.dumps({'event': 'second_card', 'free': second, 'note': note}), flush=True)\n"),
    ("    W = min(job['workers'], max(1, len(chosen) - len(done)))\n",
     "    left = max(1, len(chosen) - len(done))\n"
     "    numbers = list(range(min(job['workers'], left)))\n"
     "    if second:\n"
     "        numbers += [job['workers'] + i for i in range(min(job['second_card']['workers'], max(0, left - job['workers'])))]\n"
     "    W = len(numbers)\n"),
    ("stderr=open(ctl / ('worker_%02d.err' % i), 'wb')) for i in range(W)]",
     "stderr=open(ctl / ('worker_%02d.err' % i), 'wb'),\n"
     "                              env=dict(os.environ, CUDA_VISIBLE_DEVICES=job['second_card']['gpu_uuid']) if i >= job['workers'] else None) for i in numbers]"),
    ("            if any(i['identity'] != ids[0]['identity'] or i['flags'] != ids[0]['flags'] for i in ids):\n", "            if not same_model(ids, job):\n"),
    ("worker_rc=[p.returncode for p in procs], program_sha256", "worker_rc=[p.returncode for p in procs],\n                  worker_cards={p.name[6:8]: json.loads(p.read_text(encoding='utf-8'))['card'] for p in sorted(ctl.glob('ready_*.json'))}, program_sha256"),
    ("    p.add_argument('--gpu-increment-mib', type=int)\n", "    p.add_argument('--gpu-increment-mib', type=int)\n    p.add_argument('--second-increment-mib', type=int, default=0)\n"),
]


def two_cards(text):
    for a, b in EDITS:
        if text.count(a) != 1:
            raise SystemExit('REFUSED: ledger program has %d of %r' % (text.count(a), a[:70]))
        text = text.replace(a, b)
    return text
