import json
from pathlib import Path


def public_case(records):
    return all(type(value) is bool for value in records)


def main():
    path = Path(__file__).resolve().parent / 'records/R2_local.jsonl'
    boundary = json.loads(path.read_text(encoding='utf-8').splitlines()[1])['boundary']
    observed = public_case(boundary['normal_bits'])
    mutated = public_case([{'passed': boundary['normal_bits'][0], 'member_count': 1}, boundary['normal_bits'][1]])
    result = {'saved_public_values': {'observed': observed, 'expected': True},
              'one_public_member_field': {'observed': mutated, 'expected': False}}
    print(json.dumps(result))
    if not observed or mutated:
        raise ValueError('public receipt boundary')


if __name__ == '__main__':
    main()
