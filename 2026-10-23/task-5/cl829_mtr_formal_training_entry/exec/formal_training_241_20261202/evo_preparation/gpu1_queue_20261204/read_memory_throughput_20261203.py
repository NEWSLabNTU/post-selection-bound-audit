"""Summarize existing formal training records; perform no training or data benchmark."""
import argparse
import json
import math
from pathlib import Path


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('run_dir')
    parser.add_argument('--complete-epoch',action='store_true',help='use the actual complete first epoch instead of the provisional prefix')
    parser.add_argument('--overhead-seconds',type=float,required=True,
                        help='actual elapsed preparation plus measured/projected initialization and receipt overhead')
    args=parser.parse_args()
    run=Path(args.run_dir)
    record=json.loads((run/'run_record.json').read_bytes())
    assert record['mode']=='train' and record['seed']==20261006
    values=record['values']
    assert values['run_identity']=='cl829-mtr-womd-s20261006-a0003'
    assert values['train_batch_size']==64 and values['accumulate_grad_batches']==4
    rows=[json.loads(line) for line in (run/'timing_rank0.jsonl').read_text().splitlines() if line]
    count=math.ceil(486484/64) if args.complete_epoch else 2048
    rows=[row for row in rows if row['epoch']==1 and row['batch_idx']<count]
    assert [row['batch_idx'] for row in rows]==list(range(count)), 'await the requested consecutive formal microbatches'
    assert all(row['samples']==64 for row in (rows[:-1] if args.complete_epoch else rows))
    if args.complete_epoch: assert rows[-1]['samples']==20
    span=sum(row['samples'] for row in rows)
    root_ids=set()
    with Path(values['mtr']['order']['path']).open() as stream:
        for i,line in enumerate(stream):
            if i>=span: break
            root_ids.add(json.loads(line)['root_id'])
    def stats(part):
        total=sum(row['before_batch_s']+row['batch_s'] for row in part)
        return {'microbatches':len(part),'elapsed_seconds':total,'seconds_per_microbatch':total/len(part),
                'batch_seconds_mean':sum(row['batch_s'] for row in part)/len(part),
                'between_batch_seconds_mean':sum(row['before_batch_s'] for row in part)/len(part)}
    cold,steady=stats(rows),stats(rows[64:])
    total_microbatches=3*40*math.ceil(486484/64)
    projected=cold['seconds_per_microbatch']*total_microbatches+args.overhead_seconds
    print(json.dumps({'run_identity':values['run_identity'],'run_dir':str(run),'config_file_sha256':record['config_file_sha256'],
          'frozen_order_sha256':values['mtr']['order']['sha256'],'consecutive_samples':span,
          'distinct_training_roots_in_window':len(root_ids),'window':'complete first epoch' if args.complete_epoch else 'provisional first 2048 microbatches',
          'inclusive_window':cold,'after_first_64_microbatches':steady,
          'total_microbatches_three_seeds':total_microbatches,'overhead_seconds':args.overhead_seconds,
          'projected_total_days':projected/86400,'within_fourteen_days_on_this_estimate':projected<=14*86400,
          'interpretation':'conditional projection; shared load and later data/receipts remain observations'},indent=2,sort_keys=True))


if __name__=='__main__':
    main()
