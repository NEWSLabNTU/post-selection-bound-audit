"""Read back the completed formal half of the first seed using its immutable receipts."""

import argparse
import json

from collect_full02_seed import MIG, REMOTE, SSH, TASK, check, gpu_summary, ledger, read, sha, transfer


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('call',type=int)
    number = args.parse_args().call
    source = SSH/'ssh142_log'/f'{number:04}_10.2.15.142'
    meta = read(source/'meta.json')
    stdout = source/'stdout.txt'
    check('wrapped formal snapshot identity',(meta['rc'],sha(stdout)),(0,meta['stdout_sha256']))
    name = 'FULL02_FORMAL06_EVIDENCE '
    snapshots, = [json.loads(line[len(name):]) for line in stdout.read_text(encoding='utf-8').splitlines()
                  if line.startswith(name)]
    work = REMOTE/'seed_20261006'
    suffixes = dict(formal_header='formal/HEADER.json',formal_index='formal/INDEX.json',
                    formal_complete='formal/COMPLETE.json',formal_gpu='formal.gpu.json',model_check='model_check.json',
                    final_checkpoint='final_checkpoint.json')
    check('exact formal names',set(snapshots),set(suffixes))
    pinned = dict(formal_index='0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95',
                  formal_complete='8897c29c25f65c56a68738b93ce7ed019e4a31204dc30271bf2cc2613033267a',
                  formal_gpu='454abe58bee86252fa9da18dc5c5849aa22b258539d76b551051d8c9c76d866b',
                  model_check='98e4845ad719586b7ee3aad126ed6bfef19d607bfc539c67eaf52e4d2eb74b98')
    folder = TASK/'records/s20261006_formal_first_readback'
    files = {}
    for key,rel in suffixes.items():
        record = snapshots[key]
        origin = work/rel
        check(key+' exact remote name',record['path'],str(origin))
        if key in pinned:
            check(key+' predecessor hash',record['sha256'],pinned[key])
        files[key] = dict(remote=origin,local=folder/(key+'.json'),sha256=record['sha256'])
    folder.mkdir()
    transfer(folder,files)
    head, ledger_sha = ledger(files,'formal')
    stats = gpu_summary(files['formal_gpu']['local'])
    check('recorded formal card and model control',(stats['card'],head['controls_sha256']),(MIG,pinned['model_check']))
    check('formal checkpoint readback',read(files['final_checkpoint']['local'])['sha256'],head['model']['checkpoint_sha256'])
    evidence = folder/'FORMAL_EVIDENCE.json'
    data = dict(seed=20261006,ledger_sha256=ledger_sha,gpu=stats,files=snapshots)
    with evidence.open('x',encoding='utf-8',newline='\n') as output:
        json.dump(data,output,sort_keys=True,allow_nan=False)
        output.write('\n')
    print('FULL02_FORMAL06_READBACK_PASS',json.dumps(dict(path=str(evidence),sha256=sha(evidence)),sort_keys=True),flush=True)


if __name__ == '__main__':
    main()
