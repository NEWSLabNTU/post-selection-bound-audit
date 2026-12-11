"""Mechanical check of ENTRYPOINT_SPEC.md: every test and file it names exists, and every prompt section 5 counterexample has a test."""
import os
import re
import unittest

import fixture_factory as ff

HERE = os.path.dirname(os.path.abspath(__file__))


def all_test_names():
    names = set()
    for name in os.listdir(HERE):
        if name.endswith('.py'):
            with open(os.path.join(HERE, name), encoding='utf-8') as handle:
                names.update(re.findall(r'def (test_\w+)\(', handle.read()))
    return names


def spec_text():
    with open(os.path.join(ff.ROOT, 'ENTRYPOINT_SPEC.md'), encoding='utf-8') as handle:
        return handle.read()


class SpecRefTests(unittest.TestCase):
    def test_every_named_test_exists(self):
        named = set(re.findall(r'`(test_\w+)`', spec_text()))
        self.assertGreater(len(named), 90)
        self.assertEqual(sorted(named - all_test_names()), [])

    def test_every_named_file_exists(self):
        named = set(re.findall(r'`((?:tests/)?[\w./]+\.(?:py|md|json))`', spec_text()))
        allowed_elsewhere = {'cross_stage_ledger.py', 'base_dataset.py', 'run_full_autobot_h5.py', 'fit_loop.py', 'training_epoch_loop.py',
                             'PROMPT_CL_v0_89_training_entrypoint_local.md', 'SERIAL_CONFIG_C2R_v4_1_B.json', 'test_spec_refs.py'}
        missing = [n for n in named if n not in allowed_elsewhere and not os.path.exists(os.path.join(ff.ROOT, n))]
        self.assertEqual(sorted(missing), [])

    def test_named_functions_exist_in_named_files(self):
        pairs = re.findall(r'`([\w]+\.py)` `(\w+)`', spec_text())
        self.assertGreater(len(pairs), 20)
        for filename, symbol in pairs:
            with open(os.path.join(ff.ROOT, filename), encoding='utf-8') as handle:
                self.assertRegex(handle.read(), r'(def|class) %s\b|^%s\b' % (symbol, symbol), '%s %s' % (filename, symbol))

    def test_prompt_section_5_counterexamples_have_tests(self):
        wanted = {
            '配置待裁定拒绝': 'test_pending_marker_refused_formal', 'SHA 不符': 'test_config_sha_mismatch_refused',
            '验证路径': 'test_validation_path_in_config_rejected', '遗漏': 'test_membership_missing', '多余': 'test_membership_extra',
            '重复': 'test_membership_duplicate', '计数不符': 'test_membership_count_mismatch', 'max_data_num': 'test_max_data_num_below_H_rejected',
            '曝光对照': 'test_reconcile_mismatch_named', '环': 'test_cycle_rejected', '父 SHA 缺失': 'test_parent_sha_missing_rejected',
            'epoch 重复': 'test_epoch_duplicate_rejected', '跳号': 'test_epoch_skip_rejected', '叶子无理由': 'test_leaf_change_without_reason_rejected',
            '修改时间': 'test_mtime_newest_unregistered_refused', '预留不足': 'test_budget_reservation_short', '低于下限': 'test_budget_global_below_floor',
            '两份并存': 'test_budget_two_copy_peak_exceeds', '逐位相同': 'test_compare_identical_runs_pass', '末位不同': 'test_compare_last_ulp_loss_differs',
            '张量不同': 'test_compare_one_tensor_differs', '40-30-100': 'test_chain_40_resume_30_to_100'}
        missing = {k: v for k, v in wanted.items() if v not in all_test_names()}
        self.assertEqual(missing, {})


if __name__ == '__main__':
    unittest.main()
