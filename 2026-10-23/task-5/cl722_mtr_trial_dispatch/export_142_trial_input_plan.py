"""Export the exact 142 receiver plan from its bound readback receipt."""
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
RECEIPT = HERE.parent / 'cl447_wayformer_train_h5_build/remote/ssh142_log/0063_10.2.15.142/stdout.txt'
PLAN_SHA = 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc'


def main():
    raw = RECEIPT.read_bytes().replace(b'\r\n', b'\n')
    _, opening, remainder = raw.partition(b'TRIAL_INPUT_PLAN_BEGIN\n')
    plan, closing, _ = remainder.partition(b'TRIAL_INPUT_PLAN_END\n')
    observed = hashlib.sha256(plan).hexdigest()
    print(f'PLAN_SHA256 expected={PLAN_SHA} observed={observed}')
    if not opening or not closing or observed != PLAN_SHA:
        raise ValueError('the receiver plan is missing or does not match receipt 0061')
    values = json.loads(plan)
    print(f'GPU0_SELECTED_QUERY {values["gpu0_selected_smi"]!r}')
    output = HERE / 'trial_input_plan_142_r3_20261128.json'
    with output.open('xb') as stream:
        stream.write(plan)
    print(f'EXPORTED_RECEIVER_PLAN {output.name}')


if __name__ == '__main__':
    main()
