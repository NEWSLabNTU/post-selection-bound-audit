"""Research 11, DenseTNT K6 a03 cross-family static review: ONE call to the OpenAI Responses API.
Owner, 2026-12-19 in chat: "如果你需要跨家族复审，你可以直接调用OpenAI API，本机终端保存有API KEY".

Uses the call script of the held-out 7b apply review unchanged
(T5\\cl999_heldout_protected_build_prep\\apply_review_packet\\review\\call_review.py, loaded as a module);
only the packet, instructions, output names and provenance fields are set here.
Model gpt-6.2-astra, reasoning effort high (the owner's choice for the earlier review calls),
max_output_tokens not set. The key is read from OPENAI_API_KEY only and never printed or written.

usage: python -B call_k6.py --dry | --mock DIR | --send
"""
import hashlib, importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
SRC = os.path.join(T5, 'cl999_heldout_protected_build_prep', 'apply_review_packet', 'review', 'call_review.py')
assert hashlib.sha256(open(SRC, 'rb').read()).hexdigest() == 'c28c3092b120dbb6a46fe6b0cf807329d62d4a1d47b1e43440c61d14ed7bcfaf', 'call script changed'
spec = importlib.util.spec_from_file_location('call_review', SRC)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.HERE = HERE
m.PACKET = os.path.join(HERE, 'PACKET_K6_A03_XREVIEW.md')
m.INSTR = os.path.join(HERE, 'INSTRUCTIONS_K6_A03_XREVIEW.md')
m.PACKET_SHA = '7498c031946e49ff757742e22a35f1eee5529c9dc89b6919f2b0f2b6338adcd7'
m.INSTR_SHA = '2928557a3fdc7692575d85210af7fc643593d45461e813eca09af7cae16769b1'
m.DISPATCH_SHA = None
m.EFFORT_SOURCE = 'same as the 7b review calls (owner chose high on 2026-12-06); owner chat instruction 2026-12-19'
m.OUT_REVIEW = 'REVIEW_K6_A03_GPT.md'
m.OUT_RECEIPT = 'GPT_RECEIPT_K6_A03.json'
m.OUT_RAW = 'GPT_RAW_RESPONSE_K6_A03.json'
_base = m.base_meta


def base_meta(pb, ib, body):
    d = _base(pb, ib, body)
    d['packet_file'] = 'T5\\cl1329_keyan11\\newnum\\a03\\xreview\\PACKET_K6_A03_XREVIEW.md'
    d['instructions_file'] = 'T5\\cl1329_keyan11\\newnum\\a03\\xreview\\INSTRUCTIONS_K6_A03_XREVIEW.md'
    d['wrapper_sha256'] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    d['authorization'] = 'owner chat instruction 2026-12-19 (no dispatch file)'
    return d


m.base_meta = base_meta
m.main()
