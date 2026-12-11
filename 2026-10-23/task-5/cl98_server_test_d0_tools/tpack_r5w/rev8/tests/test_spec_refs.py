"""Mechanical check of RULING_MECHANISM_TEST.md and TEST_MAPPING.md: every test and file they name exists, and each ruled counterexample has a test."""
import os
import re
import unittest

import fixture_factory as ff

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ('RULING_MECHANISM_TEST.md', 'TEST_MAPPING.md')


def all_test_names():
    names = set()
    for name in os.listdir(HERE):
        if name.endswith('.py'):
            with open(os.path.join(HERE, name), encoding='utf-8') as handle:
                names.update(re.findall(r'def (test_\w+)\(', handle.read()))
    return names


def doc_text():
    out = []
    for name in DOCS:
        with open(os.path.join(ff.DELIVERY, name), encoding='utf-8') as handle:
            out.append(handle.read())
    return '\n'.join(out)


class SpecRefTests(unittest.TestCase):
    def test_every_named_test_exists(self):
        named = set(re.findall(r'`(test_\w+)`', doc_text()))
        self.assertGreater(len(named), 60)
        self.assertEqual(sorted(named - all_test_names()), [])

    def test_template_points_at_real_tests(self):
        from entry_config import FIELDS
        named = {t for spec in FIELDS.values() for t in spec[3]}
        self.assertEqual(sorted(named - all_test_names()), [])

    def test_every_named_source_file_exists(self):
        named = set(re.findall(r'`(\w+\.py)`', doc_text()))
        allowed_elsewhere = {'cross_stage_ledger.py', 'shared_budget.py', 'ledger_client.py', 'base_dataset.py', 'fit_loop.py', 'training_epoch_loop.py', 'trainer.py', 'supervisor.py', 'serial_driver.py'}
        missing = [n for n in named - allowed_elsewhere if not os.path.exists(os.path.join(ff.ROOT, n)) and not os.path.exists(os.path.join(HERE, n))]
        self.assertEqual(sorted(missing), [])

    def test_named_functions_exist_in_named_files(self):
        pairs = re.findall(r'`(\w+\.py)` `(\w+)`', doc_text())
        self.assertGreater(len(pairs), 15)
        for filename, symbol in pairs:
            with open(os.path.join(ff.ROOT, filename), encoding='utf-8') as handle:
                self.assertRegex(handle.read(), r'(?m)(def|class) %s\b|^%s\b' % (symbol, symbol), '%s %s' % (filename, symbol))

    def test_ruled_counterexamples_have_tests(self):
        wanted = {
            '23:14 完成行次序': 'test_after_save_failure_leaves_no_completion_line', '23:14 完成行不等于合格': 'test_forged_completion_line_is_not_a_candidate',
            '23:14 谱系与日志计费': 'test_budget_rows_are_charged_too', '23:14 initial_model_state': 'test_initial_model_state_mid_write_recheck_stops',
            '23:14 运行记录在预占后': 'test_run_record_and_manifest_after_the_reservation', '23:20 结算不授效力': 'test_settled_state_alone_is_no_pass',
            '23:20 跨根主链': 'test_resume_new_root_cross_root_chain', '23:20 只读绑定根': 'test_unbound_root_refused',
            '23:24 不写回旧根': 'test_store_refuses_old_root', '23:24 先写后计入': 'test_store_refuses_without_budget', '23:24 不止一条通过': 'test_historic_pass_then_revocation_unusable',
            '23:36 分叉': 'test_fork_blocks', '23:36 多个末端': 'test_two_unreplaced_ends_block', '23:36 不按顺序': 'test_order_and_time_never_pick',
            '23:36 跨对象': 'test_cross_object_reference_rejected', '23:36 缺失': 'test_missing_reference_rejected', '23:36 成环': 'test_cycle_rejected',
            '23:36 撤销末端': 'test_historic_pass_then_revocation_unusable', '23:36 旧规则版本': 'test_old_rule_version_pass_not_carried',
            '13:20 启动器未运行': 'test_launcher_absent_refused', '13:20 变量不符': 'test_variable_changed_after_launcher_refused', '13:20 解释器参数': 'test_extra_interpreter_argument_refused',
            '13:38 共同上限': 'test_application_shared_cap', '附言一 devices': 'test_devices_integer_refused', '4.10 规格': 'test_segment_spec_refusals',
            '§2 S 字段': 'test_every_s_field_missing_refused', '主链 40-30-100': 'test_chain_40_resume_30_to_100', '配置待裁定拒绝': 'test_pending_marker_refused_formal',
            '遗漏': 'test_membership_missing', '两份并存': 'test_budget_two_copy_peak_exceeds', '逐位相同': 'test_compare_identical_runs_pass'}
        missing = {k: v for k, v in wanted.items() if v not in all_test_names()}
        self.assertEqual(missing, {})


if __name__ == '__main__':
    unittest.main()
