from rv_common import *
out = R / 'b'; out.mkdir()
S6, S7, S8 = d.SEEDS
# 3. F_product write fails: what can the later joint process still do
p, f = stage(S6, out / 's3', refuse=['F_product'])
print('stage 3', p.failure, p.unrecorded, sorted(p.receipts), f.log)
try:
    back(S6, p.receipts, out / 's3'); print('restore: accepted')
except Exception as e:
    print('restore raises', type(e).__name__, e)
# 4. a sink for which failed() is the last call of a seed, as in the original program
class Last(d.Folder):
    over = False
    def begin_exclusive(self, seed, arm):
        if self.over: raise RuntimeError('seed already closed as failed')
        return super().begin_exclusive(seed, arm)
    def failed(self, seed, arm, kind):
        self.over = True
        super().failed(seed, arm, kind)
p, f = stage(S6, out / 's4', refuse=['F_statistics'], folder=Last)
print('stage 4', p.failure, p.unrecorded, sorted(p.receipts), f.log)
# 5. a build error before the record is opened: which file does failed() meet
keepf = st.fields30.table
st.fields30.table = lambda s: 1 / 0
try:
    p, f = stage(S6, out / 's5')
finally:
    st.fields30.table = keepf
print('stage 5', p.failure, p.unrecorded, sorted(p.receipts), f.log)
