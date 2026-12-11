"""CL543: "name the file and line that require" the agent review.  Prints every line of the named dispatches that speaks of agents, review by
agents or orchestration, with file:line, so that each can be read.  It decides nothing.
Scope: files named by path in this session's dispatches, opened one by one; no search.
Not read: CL471 supplements 01-03, whose paths are not at hand (asked, not searched)."""
import pathlib
import re

T = pathlib.Path(__file__).resolve().parent.parent.parent
FILES = ['cl471_wayformer_training/PROMPT_CL471_wayformer_formal_training_142.md',
         'cl471_wayformer_training/RULINGS_2026-11-21_2026_wayformer_training_settings.md',
         'cl498_cl471_daemon_v3/PROMPT_CL471_SUPPLEMENT_05_precondition_daemon_v3.md',
         'cl503_cl471_s05_gate/PROMPT_CL471_SUPPLEMENT_06_v3_1_logs_on_tmp3.md',
         'cl508_cl471_s06_gate/GATE_CL471_S06_AND_RULINGS.md',
         'cl522_cl471_home_alarm/RULING_CL471_HOME_ALARM.md',
         'cl527_check_discipline_v3/DISPATCH_CHECK_DISCIPLINE_v3.md',
         'cl528_cl471_hold_and_move/RULING_CL471_HOLD_AND_MOVE.md',
         'cl530_rule13_application/NOTE_RULE13_APPLICATION.md',
         'cl534_server_first_and_three_rulings/RULING_CL471_SERVER_FIRST.md',
         'cl536_rulings_0025/RULING_CL471_JUDGE_RERUN.md',
         'cl539_rulings_0054/RULING_CL471_REHEARSAL_RERUN.md',
         'cl543_cl471_counts_watcher/RULING_CL471_COUNTS_AND_WATCHER.md']
pattern = re.compile(r'代理|审读|多代理|工作流|subagent|agent review|orchestration|workflow', re.I)
hits = 0
for rel in FILES:
    lines = (T / rel).read_text(encoding='utf-8').replace('\r', '').split('\n')
    for n, line in enumerate(lines, 1):
        if pattern.search(line):
            hits += 1
            print('%s:%d: %s' % (rel, n, line.strip()))
print('AGENT_LINES files=%d lines=%d' % (len(FILES), hits))
