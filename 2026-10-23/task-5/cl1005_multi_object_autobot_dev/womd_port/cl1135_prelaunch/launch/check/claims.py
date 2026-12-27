"""Claims of one document: every tag is made from the file itself, at the moment the text is generated."""
import hashlib

T5 = '../../../../'
L = 'cl1005_multi_object_autobot_dev/womd_port/cl1135_prelaunch/'
S = L + 's05/'


def H(p):
    return hashlib.sha256(open(T5 + p, 'rb').read()).hexdigest()


class Claims:
    def __init__(self):
        self.rows, self.tags = [], {}

    def _add(self, row):
        if row not in self.tags:
            self.tags[row] = 'C%02d' % (len(self.rows) + 1)
            self.rows.append('%s | %s' % (self.tags[row], row))
        return '[%s]' % self.tags[row]

    def sha(self, p):
        return self._add('sha | T5\\%s | %s' % (p.replace('/', '\\'), H(p)))

    def line(self, p, x, nth=0):
        i = [k for k, y in enumerate(open(T5 + p, encoding='utf-8').read().split('\n'), 1) if x in y]
        assert i and '|' not in x and '"' not in x, (p, x, i)
        return self._add('line | T5\\%s | %d | contains "%s"' % (p.replace('/', '\\'), i[nth], x))

    def exe(self, p):
        return self._add('exec | T5\\%s | %s' % (p.replace('/', '\\'), H(p)))

    def block(self, n01):
        return '```claims\n' + '\n'.join(self.rows) + '\nN01 | nocode | ' + n01 + '\n```\n'
