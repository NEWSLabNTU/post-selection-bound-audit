"""Exercise the narrow GPU 0 exception against receipt 0060 and single mutations."""
import ast
import subprocess
from pathlib import Path
from unittest.mock import patch

import trial_guard_r3 as guard


HERE = Path(__file__).resolve().parent
RECEIPT = HERE.parent / 'cl447_wayformer_train_h5_build/remote/ssh142_log/0060_10.2.15.142/stdout.txt'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'


def rejection(name, operation):
    try:
        operation()
    except ValueError as error:
        print(f'{name} expected=refuse observed={error}')
    else:
        raise AssertionError(f'{name}: invalid observation passed')


def main():
    raw = RECEIPT.read_text(encoding='utf-8')
    lines = raw.splitlines()
    end = next(index for index, text in enumerate(lines) if text.startswith('GPU0_SELECTED_SMI_RC '))
    table = '\n'.join(lines[4:end])
    listing = '\n'.join(lines[:3])
    unrelated = next(line for line in lines if line.startswith('GPU-548f003a'))
    busy_gpu1 = ', '.join(unrelated.split(', ')[:2])

    def report(status=14, stdout=table, stderr=''):
        return subprocess.CompletedProcess(('nvidia-smi', '-i', '0'), status, stdout, stderr)

    def validate(listing_output=listing, processes=busy_gpu1, selected=None):
        def run(*args):
            if args == ('nvidia-smi', '-L'):
                return subprocess.CompletedProcess(args, 0, listing_output, '')
            if args[1].startswith('--query-compute-apps'):
                return subprocess.CompletedProcess(args, 0, processes, '')
            if args == ('nvidia-smi', '-i', '0'):
                return selected if selected is not None else report()
            raise AssertionError(f'unexpected command: {args}')

        with patch.object(guard, 'run', run):
            return guard.require_idle_mig(MIG)

    out = validate()
    expected = {'uuid': MIG, 'occupied': False, 'nvidia_smi_mig_total_mib': 40443,
                'nvidia_smi_mig_used_mib': 1, 'gpu0_selected_smi': {'status': 14, 'warning': guard.INFOROM}}
    print(f'GOOD_0060 expected={expected!r} observed={out!r}')
    if out != expected:
        raise AssertionError('valid 0060 changed over status recognition')
    plain = table.replace(guard.INFOROM, '')
    if validate(selected=report(0, plain))['gpu0_selected_smi'] != {'status': 0, 'warning': None}:
        raise AssertionError('normal clean output did not pass')
    rejection('OTHER_STATUS', lambda: validate(selected=report(15)))
    rejection('MISSING_INFO_ROM_WARNING', lambda: validate(selected=report(14, plain)))
    rejection('OTHER_WARNING', lambda: validate(selected=report(stderr='WARNING: other diagnostic')))
    rejection('OTHER_DIAGNOSTIC_TEXT', lambda: validate(selected=report(14, table + '\nNVML malfunction')))
    rejection('OTHER_CARD_WARNING', lambda: validate(selected=report(14, table.replace('0000:01:00.0', '0000:02:00.0'))))
    rejection('OTHER_CARD_TABLE', lambda: validate(selected=report(14, table.replace('00000000:01:00.0', '00000000:02:00.0'))))
    rejection('WRONG_UUID', lambda: validate(listing_output=listing.replace(MIG, 'MIG-0000')))
    rejection('OCCUPIED', lambda: validate(processes=f'{MIG}, 77'))
    rejection('UNKNOWN_PROCESS_ROW', lambda: validate(processes='[Not Supported]'))
    rejection('MISSING_CAPACITY', lambda: validate(selected=report(14, table.replace('40443MiB', 'N/A'))))
    rejection('OTHER_COMMAND_WARNING', lambda: validate(listing_output=listing + '\n' + guard.INFOROM))
    for name in ('trial_guard_r3.py', 'finalize_trial_bindings_r3.py', 'trial_run_r3.py', 'prepare_trial_binding_r3.py'):
        ast.parse((HERE / name).read_text(encoding='utf-8'), filename=name)
    print('CL722_GPU0_R3_ACCEPTANCE_PASS')


if __name__ == '__main__':
    main()
