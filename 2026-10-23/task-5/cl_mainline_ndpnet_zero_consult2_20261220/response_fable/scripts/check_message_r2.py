"""Independent check of the message built by call_consult_r2.py: rebuild it from the raw bytes by a second route (the
separators written out by hand) and compare. Sends nothing, writes nothing, does not print the contents."""
import hashlib, importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cc', os.path.join(HERE, 'call_consult_r2.py'))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)
opening, heads, blobs, message = cc.build_message()
r2, r1, fab, gpt = blobs
want_open = ('下面是一份独立意见问询包（第二轮）和三份附件。请通读后回答问询包第 8 节的十个问题。每题写结论、理由、依据的是哪一条事实、'
             '把握有多大（0 到 1）。请分清：从条文和数据能推出的、你的判断、需要补量才能回答的。你无法打开文中引用的文件，'
             '只依据这里的文字作答；认为事实不足，请在第 10 题说明。')
H = ['===== 附件一：第一轮问询包全文 =====', '===== 附件二：第一轮 Fable 的答复全文 =====', '===== 附件三：第一轮 GPT 的答复全文 =====']
# r2 and r1 end with one newline, so one more newline makes the blank line; fab has none, so two are needed
by_hand = b''.join([want_open.encode(), b'\n\n', r2, b'\n', H[0].encode(), b'\n', r1, b'\n',
                    H[1].encode(), b'\n', fab, b'\n\n', H[2].encode(), b'\n', gpt])
mb = message.encode('utf-8')
checks = [('opening', opening == want_open, True), ('header lines', heads, H),
          ('r2/r1/fable/gpt end with newline', [b.endswith(b'\n') for b in blobs], [True, True, False, False]),
          ('r2/r1 end with two newlines', [b.endswith(b'\n\n') for b in (r2, r1)], [False, False]),
          ('message sha256', hashlib.sha256(mb).hexdigest(), hashlib.sha256(by_hand).hexdigest()),
          ('message bytes', len(mb), len(by_hand))]
bad = 0
for name, obs, exp in checks:
    bad += obs != exp
    print('%s: observed %r expected %r %s' % (name, obs, exp, 'OK' if obs == exp else 'FAIL'))
print('compared %d items, mismatches %d' % (len(checks), bad))
sys.exit(1 if bad else 0)
