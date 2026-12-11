"""Report body r3 from r2, which stays untouched.  Why, written before this run: records/report_review_02/workflow_result.json (final-1 to -4),
the five-workflow agent counts of records/agent_events_02, and GPU1's margin from the latest complete saved probe.

Every anchor must occur exactly once.   usage: python -I -B derive_report_r3.py TICK_FILE OUT_MD"""
import hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
tick, out = sys.argv[1:]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
with open(os.path.join(HERE, 'step4_report_body_r2.md'), encoding='utf-8') as f:
    text = f.read()
with open(tick, encoding='utf-8') as f:
    probe = f.read()
with open(os.path.join(HERE, 'records', 'agent_events_02', 'output.txt'), encoding='utf-8') as f:
    events = f.read()
if 'RULE13_QUOTE agents=26 with_the_rule_in_the_prompt=26' not in events or "{'auto_saved_result': 3, 'grep_whole_start_script': 12}" not in events:
    sys.exit('STOP: agent events')
at = re.search(r'^time=(\S+)$', probe, re.M).group(1)
used = int(re.search(r'^1, (\d+) MiB', probe, re.M).group(1))
if 'probe_end' not in probe:
    sys.exit('STOP: incomplete probe')
after = 32607 - used + 10258


def sub(old, new):
    global text
    if text.count(old) != 1:
        sys.exit('STOP: anchor %r occurs %d times' % (old[:70], text.count(old)))
    text = text.replace(old, new)


sub('accept. For (b): leave M_Y running, run the post-start check, report; never restart on `watch=gone` alone |',
    'accept. For (b): leave M_Y running, run the post-start check, report. Unless `launched` was saved, that check gives 30 and runs none of its '
    '38 checks, so **M_Y would train unverified until you rule**. Never restart on `watch=gone` alone |')
sub("If no step log appears within 1,800 s of `launched`, collect anyway and report.",
    "When the `watch_phase=launched` event arrives, also start `sleep 1800` as a further background task: neither poll4 nor its waiter signals a "
    "step log that never appears, so that task's exit is the wake. If no step log has appeared by then, collect anyway and report.")
sub('sha256sum -c frozen.sha256 )\n( cd ', 'sha256sum -c frozen.sha256 ) &&\n( cd ')
sub('frozen/INPUTS.sha256 )\npython ', 'frozen/INPUTS.sha256 ) &&\npython ')
sub('collect_poststart_my.sh <absolute new prefix> 300\npython ', 'collect_poststart_my.sh <absolute new prefix> 300 &&\npython ')
sub('Exit 20: collect again later, under a new prefix. Exit 10, 30 or 40: stop and report.',
    "A failed SHA check or a non-zero exit of `send_one.py`: stop, report, do not resend. The verifier's exit 20: collect again later, under a "
    "new prefix. Its exit 10, 30 or 40: stop and report.")
sub("**Not checked: the scope of §3.3's deletion list, and §3.4**", "**Not checked: §3.3's deletion list and its scope, and §3.4**")
sub('Workflows for static review, the build of part 5 and the review of this report. All 25 agents of the first four workflows had rule 13 in their prompt (`R\\agent_events_01`).',
    'Five workflows, 26 agents: two static reviews, the build of part 5, and two reviews of this report. All 26 had rule 13 in their prompt (`R\\agent_events_02`).')
sub('Its review found 87 issues, 86 confirmed and 1 uncertain (`R\\report_review_01`); this text replaces that draft.',
    'Its review found 87 issues, 86 confirmed and 1 uncertain (`R\\report_review_01`); this text replaces that draft. A second check found no blocker '
    'and four MAJOR points (`R\\report_review_02`). They are applied here by script; that last edit was not reviewed again.')
text = text.rstrip('\n') + ('\n\n**GPU1\'s margin is shrinking.** At %s it had %s MiB used, against 19,412 at 00:23. Less M_X\'s 10,258 MiB that leaves an '
                            'estimated %s MiB free once M_X ends, %s MiB above the 16,384 threshold. If others take more than that, M_Y waits for '
                            'the card, and poll4 raises no alarm for such a wait (4.2).\n'
                            % (at, format(used, ','), format(after, ','), format(after - 16384, ',')))
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('%s  %s' % (hashlib.sha256(text.encode('utf-8')).hexdigest(), os.path.basename(out)))
print('GPU1 at=%s used=%d free_after_mx=%d margin=%d' % (at, used, after, after - 16384))
