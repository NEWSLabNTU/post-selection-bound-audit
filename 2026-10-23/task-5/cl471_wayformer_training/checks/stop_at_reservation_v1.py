"""CL471 rehearsal child: the real deployed train_entry, formal branch, train mode, stopped at the line before the budget reservation
(the point the entry itself marks: 'Every refusal so far left the disk untouched').  No root, no training, no checkpoint."""
import sys
sys.path.insert(0, '/home/thsxw/wf_train/entry')
import train_entry


class Reached(Exception):
    pass


def stop(values):
    print('REACHED_RESERVATION seed=%s order_seed=%s formal_branch=%s deterministic=%s benchmark=%s pin_memory=%s precision=%s workers=%s roots=%d records=%d'
          % (values['seed'], values['data_order_seed'], train_entry.entry_config.is_formal_branch(values), values['deterministic'], values['benchmark'],
             values['pin_memory'], values['precision'], values['load_num_workers'], len(values['train_roots']),
             sum(r['h_count'] for r in values['train_roots'])), flush=True)
    raise Reached()


train_entry.entry_budget.BudgetLimits.from_values = staticmethod(stop)
try:
    print('ENTRY_RETURNED code=%s' % train_entry.main(sys.argv[1:]))
    sys.exit(2)
except Reached:
    sys.exit(0)
