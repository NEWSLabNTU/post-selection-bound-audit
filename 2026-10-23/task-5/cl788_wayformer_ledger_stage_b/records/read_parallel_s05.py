"""Read back actual parallel rehearsal receipts and derive the scoped production budget."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess


task = Path(__file__).resolve().parents[1]
t5 = task.parent
records = task/'records'
logs = t5/'cl471_wayformer_training/remote/ssh142_log'
readback = records/'s05_parallel_actual'
remote = 'thsxw@10.2.15.142:/tmp3/thsxw_wf/cl788/parallel01_20261130_s05'
hosts = t5/'cl471_wayformer_training/remote/known_hosts_142'


def check(label, actual, wanted):
    print(f'{label} observed={actual} expected={wanted}', flush=True)
    if actual != wanted:
        raise ValueError(label)


def read_file(path, wanted):
    data = path.read_bytes()
    check(path.name+' SHA-256',sha256(data).hexdigest(),wanted)
    return data


def event(text, tag):
    found, = [json.loads(line[len(tag)+1:]) for line in text.splitlines() if line.startswith(tag+' ')]
    return found


def get(source, local):
    print(f'CL788_PARALLEL_READBACK {source} -> {local}',flush=True)
    subprocess.run(['scp.exe','-q','-B','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o',
                    f'UserKnownHostsFile={hosts}',source,str(local)],check=True)


def read_run(count, number):
    folder = logs/f'{number:04d}_10.2.15.142'
    meta = json.loads((folder/'meta.json').read_bytes())
    check('wrapper rc',meta['rc'],0)
    text = read_file(folder/'stdout.txt',meta['stdout_sha256']).decode()
    start = event(text,'CL788_PARALLEL_START')
    end = event(text,'CL788_PARALLEL_END')
    check('bound run process counts', (start['processes'],end['processes']), (count,count))
    local = readback/f'workers_{count}'
    local.mkdir()
    origin = remote+f'/workers_{count}'
    for name, wanted in [('PLAN.json',start['plan_sha256']),('RESULT.json',end['receipt_sha256']),('GPU.json',end['gpu_sha256'])]:
        path = local/name
        get(origin+'/'+name,path)
        read_file(path,wanted)
    result = json.loads((local/'RESULT.json').read_bytes())
    gpu = json.loads((local/'GPU.json').read_bytes())
    check('step receipt body',result,{k:v for k,v in end.items() if k not in ('time','receipt_sha256')})
    check('actual GPU workers', (gpu['status'], gpu['concurrency'], len({w['pid'] for w in gpu['workers']}),
          [w['rc'] for w in gpu['workers']],gpu['actions'],gpu['batch_histogram']),
          ('pass',count,count,[0]*count,7537,{'1':7537}))
    check('comparison has the original four windows', len(result['windows']),4)
    check('comparison counts and decision', (sum(w['actions'] for w in result['windows']), result['all_identical']),
          (7537,all(w['serial_sha256']==w['concurrent_sha256'] for w in result['windows'])))
    for window in result['windows']:
        if not window['identical']:
            name = window['window_id']+'.npz'
            get(origin+'/'+name,local/name)
            read_file(local/name,window['concurrent_sha256'])
            ref = readback/('serial_'+name)
            if not ref.exists():
                get('thsxw@10.2.15.142:/tmp3/thsxw_wf/cl788/rehearsal01_20261130_r4/rehearsal/certificate/'+name,ref)
            read_file(ref,window['serial_sha256'])
    print('PARALLEL_RUN',json.dumps(result,sort_keys=True))
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument('four_log',type=int)
    p.add_argument('eight_log',type=int)
    args = p.parse_args()
    readback.mkdir()
    results = [read_run(4,args.four_log),read_run(8,args.eight_log)]
    full = event((records/'S05_FULL_VERIFY_RAW.txt').read_text(encoding='utf-8'),'FULL_CACHE_SUMMARY')
    old = (records/'S05_READBACK_VERIFY_RAW.txt').read_text(encoding='utf-8').splitlines()
    measured = {role:event('\n'.join(old),'LEDGER_SUMMARY '+role) for role in ('formal','certificate')}
    candidate = max(results,key=lambda r:r['step_actions_s']) if all(r['all_identical'] for r in results) else None
    actions = full['total_actions']
    formal, serial = measured['formal'], measured['certificate']
    # The scope-only r6 entry still uses the measured serial certificate implementation.
    serial_hours = actions / serial['gpu_step_actions_s'] / 3600
    formal_hours = actions / formal['gpu_step_actions_s'] / 3600
    output = dict(actions_per_seed=actions, formal_step_hours=formal_hours, serial_step_hours=serial_hours,
                  r6_serial_total_step_hours=3*(formal_hours+serial_hours),
                  best_eligible_test_concurrency=candidate['processes'] if candidate else 1,
                  verified_parallel_estimate_hours=(actions/candidate['step_actions_s']/3600 if candidate else None),
                  formal_logical_bytes_per_seed=round(actions*formal['bytes']/7537),
                  certificate_logical_bytes_per_seed=round(actions*serial['bytes']/7537),
                  full_cache_archive_bytes=full['archive_bytes'])
    print('S05_SCHEDULE_ESTIMATE',json.dumps(output,sort_keys=True))


if __name__ == '__main__':
    main()
