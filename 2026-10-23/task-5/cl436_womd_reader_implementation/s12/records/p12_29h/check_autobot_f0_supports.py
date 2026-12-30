"""Incremental synthetic checks. Import fixtures, never run the first suite."""

import csv
import io
from dataclasses import replace

import autobot_p12 as ab
from autobot_f0_supports import attach_views, load_autobot_views
from check_autobot_p12 import AXIS, CACHE, FOLDS, TOOLS, fixture, report, sha


def make_source(blank_replaceable=False):
    files, permits = fixture()
    if blank_replaceable:
        key = (None, 'FEATURES_WOMD_HISTORY.csv')
        cells = list(csv.reader(io.StringIO(files[key].decode())))
        cells[2][8] = ''
        stream = io.StringIO(newline='')
        csv.writer(stream).writerows(cells)
        files[key] = stream.getvalue().encode()
        digest = sha(files[key])
        permits[key] = replace(permits[key], sha256=digest, first_read_sha256=digest)
    seen = []

    def read(seed, name):
        seen.append((seed, name))
        return files[seed, name]

    return ab.AdmittedBuffers(permits, read), seen


def reject(case, expected, invoke):
    try:
        invoke()
    except ab.InputError as exc:
        report(case, str(exc), expected)
    else:
        raise AssertionError(case)


def main():
    source, seen = make_source()
    all_view, rep = load_autobot_views(source, AXIS, CACHE, TOOLS)
    report('full_axis_original_order', list(all_view['axis']), list(AXIS))
    report('rep_support_original_keys',
           [list(rep['positions']), list(rep['keys']), list(rep['folds'])],
           [[1], [AXIS[1]], [FOLDS[1]]])
    report('two_column_axes', [len(all_view['columns']), len(rep['columns'])], [20, 36])
    for si, ((tag, rows), (rep_tag, matrix)) in enumerate(zip(all_view['seeds'], rep['seeds'])):
        report(f'first_row_kept_{si}', [tag, rep_tag, len(rows), len(rows[0]['outside']), len(rows[0]['actions']),
                                      list(rows[0]['x'][:5])],
               [f'0{6 + si}', f'0{6 + si}', 2, 0, 2, [1.25, 4.5, .01, 0., 1.5]])
        report(f'rep_value_identity_{si}', [matrix.dtype.name, list(matrix.shape), matrix[0].tolist()],
               ['float64', [1, 36], list(range(18)) + [.15, .01, 2.5] +
                [100 * si + 10 + j for j in range(15)]])
        report(f'full_physical_axis_{si}', [list(rows[1]['actions'][0]), list(rows[1]['actions'][15]),
                                           rows[1]['top_m'][15, 0, 0]],
               [['S0', None, None], ['R', 'obj-1', 'outside-z'], 100 * si + 25.25])
    report('one_read_per_member_in_combined_views', [len(seen), len(set(seen))], [20, 20])

    source, _ = make_source(blank_replaceable=True)
    reject('blank_context_on_replaceable_row', 'feature_missing',
           lambda: load_autobot_views(source, AXIS, CACHE, TOOLS))
    source, seen = make_source()
    rows = ab.load_prediction_rows(source, AXIS, CACHE, TOOLS)
    second_tag, second = rows[1]
    wrong = (rows[0], (second_tag, (second[0], dict(second[1], outside=()))), rows[2])
    reject('wrong_cross_seed_support', 'view_support', lambda: attach_views(source, AXIS, wrong))
    report('support_refusal_before_feature_read', (None, 'FEATURES_WOMD_HISTORY.csv') in seen, False)


if __name__ == '__main__':
    main()
