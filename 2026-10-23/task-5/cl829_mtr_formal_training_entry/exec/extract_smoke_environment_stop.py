"""Extract exact review candidates from the saved CL829 environment refusal."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('remote_log', type=Path)
    parser.add_argument('reference_table', type=Path)
    parser.add_argument('candidate', type=Path)
    args = parser.parse_args()
    objects = [json.loads(line) for line in args.remote_log.read_text(encoding='utf-8').splitlines()
               if line.startswith('{')]
    refused, = [event for event in objects if event.get('status') == 'not_continuable']
    exit_event, = [event for event in objects if event.get('kind') == 'CL829_SMOKE_SEGMENT_EXIT']
    allowed = json.loads(args.reference_table.read_bytes())
    fields = ('kind', 'module', 'real_path', 'sha256', 'version_attribute', 'metadata_version')
    issues = [{key: issue[key] for key in fields} for issue in refused['environment']['unmatched']]
    if refused['exit_code'] != 9 or exit_event['status'] != 9 or exit_event['gpu_compute_after'] or len(issues) != 3:
        raise ValueError('The refusal and cleanup are not the expected 118 environment-stop evidence')
    with args.candidate.open('x', encoding='utf-8', newline='\n') as handle:
        json.dump(issues, handle, indent=2, sort_keys=True)
        handle.write('\n')
    print(json.dumps({'exit': refused['exit_code'], 'after_gpu': exit_event['gpu_compute_after'],
                      'matched': len(refused['environment']['matched']), 'unmatched': len(issues),
                      'matches_142_exactly': sum(row in allowed for row in issues),
                      'candidate': str(args.candidate), 'diagnostics': issues}, sort_keys=True))


if __name__ == '__main__':
    main()
