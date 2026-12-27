"""Supersedes probe_effort_r2.py (never run): same question, parts and pass rule; the independent parts now run at the same
time and polling is every 3 s, so the probe finishes sooner.

Before the real send (dispatch, how-to-send item 5): does the GPT reasoning-effort setting take effect, and is 'max'
really the top level? Uses a neutral arithmetic question, never the consult material.

1. Anthropic models endpoint (free, no generation): effort levels and output limit of claude-fable-5-2.
2. OpenAI request with an invalid effort value (rejected before generation): the error lists the accepted values.
3. The same small question to gpt-6.3-astra at 'low' and at 'max', through the same code path as the real call.
Pass rule, fixed before running: for both runs the returned reasoning.effort equals the requested one, and the reasoning
tokens at 'max' exceed those at 'low'."""
import importlib.util, json, os, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cc', os.path.join(HERE, 'call_consult_r2.py'))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)
cc.POLL_S = 3
QUESTION = ('How many 6-digit positive integers have digit sum 27, no two adjacent digits equal, and are divisible by 11? '
            'Work without tools. Reply with the number only.')
CAP = 40000
KEY = cc.get_key('OPENAI_API_KEY')


def fable_limits():
    client = cc.anthropic.Anthropic(api_key=cc.get_key('ANTHROPIC_API_KEY'), base_url=cc.CFG['fable']['url'])
    m = json.loads(client.models.retrieve(cc.CFG['fable']['model']).to_json())
    return 'fable model info: id %s | max output tokens %s | effort %s' % (
        m.get('id'), m.get('max_tokens'), json.dumps((m.get('capabilities') or {}).get('effort')))


def ask(level):
    try:
        return cc.attempt_gpt(cc.CFG['gpt'], QUESTION, KEY, effort=level, max_out=CAP)
    except cc.CallFailed as e:
        return e


with ThreadPoolExecutor(4) as ex:
    lim, inv, low, top = ex.submit(fable_limits), *(ex.submit(ask, v) for v in ('not-a-level', 'low', 'max'))
try:
    print(lim.result())
except Exception as e:
    print('fable model info failed: %s' % cc.redact(e))
inv = inv.result()
if isinstance(inv, cc.CallFailed):
    print('invalid effort value rejected: %s' % inv.text)
else:
    print('invalid effort value was ACCEPTED (returned %s): the setting is not checked' % inv['extra']['reasoning_returned'])

seen = {}
for level, fut in (('low', low), ('max', top)):
    r = fut.result()
    if isinstance(r, cc.CallFailed):
        print('%s: FAILED %s' % (level, r.text))
        continue
    n = r['usage']['output_tokens_details']['reasoning_tokens']
    seen[level] = ((r['extra']['reasoning_returned'] or {}).get('effort'), n)
    print('%s: status %s | model %s | reasoning returned %s | output tokens %s of which reasoning %s | answer %r' % (
        level, r['finish'], r['model'], json.dumps(r['extra']['reasoning_returned']), r['usage']['output_tokens'], n,
        r['text'][:60]))
ok = len(seen) == 2 and seen['low'][0] == 'low' and seen['max'][0] == 'max' and seen['max'][1] > seen['low'][1]
print('(returned effort, reasoning tokens) by requested level: %s | effort takes effect: %s' % (seen, 'PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
