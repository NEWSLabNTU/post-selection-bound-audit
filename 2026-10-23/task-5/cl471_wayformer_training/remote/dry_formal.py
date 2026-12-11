"""CL471 dry validation of a formal config (no launch): entry_config.resolve/check_flow, the formal application row, the stop path."""
import json, sys
sys.path.insert(0, '/home/thsxw/wf_train/entry')
import entry_config, entry_ledger, entry_stop
doc = json.load(open(sys.argv[1], encoding='utf-8'))
values = entry_config.resolve(doc, 'train')
entry_config.check_flow(values, 'train', 'train')
print('formal_branch', entry_config.is_formal_branch(values))
app = entry_ledger.load_formal_application(values)
print('application ok', app['runs'][0]['run_identity'])
print('stop', entry_stop.check_at_start(values['controlled_stop'], values['output_dir']))
print('DRY_OK', values['seed'], values['pin_memory'], values['deterministic'], values['benchmark'], values['precision'], values['load_num_workers'])
