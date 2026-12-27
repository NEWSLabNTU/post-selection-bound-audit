"""Before the real send (dispatch, how-to-send item 5): does the GPT reasoning-effort setting take effect, and is 'max'
really the top level? Uses a neutral arithmetic question, never the consult material.

1. Anthropic models endpoint (free, no generation): effort levels and output limit of claude-fable-5-2.
2. OpenAI request with an invalid effort value (rejected before generation): the error lists the accepted values.
3. The same small question to gpt-6.3-astra at 'low' and at 'max', through the same code path as the real call.
Pass rule, fixed before running: for both runs the returned reasoning.effort equals the requested one, and the reasoning
tokens at 'max' exceed those at 'low'."""
import importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cc', os.path.join(HERE, 'call_consult_r2.py'))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)
QUESTION = ('How many 6-digit positive integers have digit sum 27, no two adjacent digits equal, and are divisible by 11? '
            'Work without tools. Reply with the number only.')
CAP = 40000

client = cc.anthropic.Anthropic(api_key=cc.get_key('ANTHROPIC_API_KEY'), base_url=cc.CFG['fable']['url'])
m = json.loads(client.models.retrieve(cc.CFG['fable']['model']).to_json())
print('fable model info: id %s | max output tokens %s | effort %s' % (
    m.get('id'), m.get('max_tokens'), json.dumps((m.get('capabilities') or {}).get('effort'))))

key = cc.get_key('OPENAI_API_KEY')
try:
    r = cc.attempt_gpt(cc.CFG['gpt'], QUESTION, key, effort='not-a-level', max_out=CAP)
    print('invalid effort value was ACCEPTED (returned %s): the setting is not checked' % r['extra']['reasoning_returned'])
except cc.CallFailed as e:
    print('invalid effort value rejected: %s' % e.text)

seen = {}
for level in ('low', 'max'):
    r = cc.attempt_gpt(cc.CFG['gpt'], QUESTION, key, effort=level, max_out=CAP)
    n = r['usage']['output_tokens_details']['reasoning_tokens']
    seen[level] = ((r['extra']['reasoning_returned'] or {}).get('effort'), n)
    print('%s: status %s | model %s | reasoning returned %s | output tokens %s of which reasoning %s | answer %r' % (
        level, r['finish'], r['model'], json.dumps(r['extra']['reasoning_returned']), r['usage']['output_tokens'], n,
        r['text'][:60]))
ok = seen['low'][0] == 'low' and seen['max'][0] == 'max' and seen['max'][1] > seen['low'][1]
print('returned effort: low -> %s, max -> %s | reasoning tokens: low %d, max %d | effort takes effect: %s' % (
    seen['low'][0], seen['max'][0], seen['low'][1], seen['max'][1], 'PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
