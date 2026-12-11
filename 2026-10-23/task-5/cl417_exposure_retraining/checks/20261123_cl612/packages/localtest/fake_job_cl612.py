"""CL612 local rehearsal only (WSL namespace): a stand-in job process.  argv[1] names the run's deploy folder exactly as the real job's argv
does (<ddir>/job_formal_local.py), so the watcher's process checks see it.  Modes:
  formal  live until <ctl>/<key>.finish appears (its JSON is written as <ddir>/job/terminal.json, then exit) or <ctl>/<key>.die (exit, no record)
  smoke   write one gpu_sample line to <ddir>/job/job.out, then one step row every 0.02 s to <wd>/runs/r/step_log_rank0.jsonl until terminated;
          if <ctl>/card_stop_<key> exists instead: write terminal stopped_card and exit with no row
usage: python3 fake_job_cl612.py <ddir>/job_formal_local.py formal|smoke <ctl> <wd> <key>"""
import json, os, sys, time

job_path, mode, ctl, wd, key = sys.argv[1:6]
ddir = os.path.dirname(job_path)
if mode == 'formal':
    while True:
        if os.path.exists(os.path.join(ctl, key + '.die')):
            sys.exit(0)
        p = os.path.join(ctl, key + '.finish')
        if os.path.exists(p):
            with open(os.path.join(ddir, 'job', 'terminal.json'), 'x') as f:
                f.write(open(p).read())
            sys.exit(0)
        time.sleep(0.02)
if os.path.exists(os.path.join(ctl, 'card_stop_' + key)):
    with open(os.path.join(ddir, 'job', 'terminal.json'), 'x') as f:
        f.write(json.dumps({'state': 'stopped_card', 'reason': 'own_process'}))
    sys.exit(0)
with open(os.path.join(ddir, 'job', 'job.out'), 'a') as f:
    f.write(json.dumps({'section': 'gpu_sample', 'state': 'read', 'used_mib': 10300}) + '\n')
os.makedirs(os.path.join(wd, 'runs', 'r'), exist_ok=True)
i = 0
while True:
    with open(os.path.join(wd, 'runs', 'r', 'step_log_rank0.jsonl'), 'a') as f:
        f.write(json.dumps({'epoch': 1, 'batch_idx': i, 'global_step': i + 1}) + '\n')
    i += 1
    time.sleep(0.02)
