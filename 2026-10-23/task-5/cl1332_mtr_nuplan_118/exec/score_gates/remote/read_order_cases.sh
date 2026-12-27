nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
date -Is
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
cat order_cases_r1/run.log | cut -c1-600
sha256sum order_cases_r1/*.json
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import json
for s in ('06', '07'):
    d = json.load(open('order_cases_r1/CASES_s%s.json' % s))
    print('RULES', s, d['status'], json.dumps(d['rules'], sort_keys=True))
    names = sorted({c['window'] for c in d['cases']})
    for c in d['cases']:
        print('CASE%s' % s, c['window'][:10], c['kind'], 'slot', c['slot'], 'cand', c['candidate'], 'order', c['order'], '| max %.4f at cand %d frame %d p %.6f rank %d kept %d first %d | first %d->%d p %.6f %.6f -> %.6f %.6f | scored mean %.4f max %.4f end %.4f | old choice mean %.4f max %.4f | %s'
              % (c['max_mm'], c['at_candidate'], c['at_frame'], c['at_probability'], c['at_rank'], c['at_kept'], c['at_is_first_choice'], c['first_choice_before'], c['first_choice_after'], *c['p_before'], *c['p_after'], c['scored_mean_mm'], c['scored_max_mm'], c['scored_end_mm'], c['old_choice_mean_mm'], c['old_choice_max_mm'], 'LARGEST' if c['is_largest'] else ''))
PY
echo; tail -n 1 map_ties_r1/run.out | cut -c1-3500; tail -n 2 map_ties_r1/run.err; sha256sum map_ties_r1/out/*.json*
echo READ_END
