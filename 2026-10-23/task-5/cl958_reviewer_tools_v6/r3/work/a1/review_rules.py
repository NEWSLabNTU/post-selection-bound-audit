"""Scoped v6 checks. The legacy gate owns paths, receipts and legacy checks."""
from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_UP, localcontext
from pathlib import PureWindowsPath
import re

KINDS = set("registration supplement erratum disclosure version-page ruling freeze-request".split())
NAMED = re.compile(r"CANDIDATE|REGISTRATION|ADDENDUM|ERRATUM|VERSION_PAGE|^RULINGS_", re.I)
C_TAG = re.compile(r"\[(C\d+)\]")
N_TAG = re.compile(r"\[(N\d+)\]")
NUMBER = r"[+−-]?(?:\d+(?:\.\d+)?|\.\d+)"
PRINTED_NUMBER = NUMBER + r"(?:[ \t]*[%％])?"
TOKEN = re.compile(r"(?<![\d.+−-])" + PRINTED_NUMBER + r"(?![\d%％]|\.\d)")
ZERO = re.compile(r"为零|等于零|是零")
PROSE_LITERAL = re.compile(ZERO.pattern + "|" + PRINTED_NUMBER)
PRINTED_FORMS = str.maketrans({"−": "-", "％": "%"})
SCALE = re.compile(r"(?:per-system|mean-of-ratios|ratio-of-means|pooled|single|registered:[^\s|]+)\Z")
ATTR = re.compile(r"裁定|同意|批准|原话|确认|答复|决定|说")
OWNER_EXCEPTION = re.compile(r"[由待请须]负责人|负责人(?:没有|未)")
EQUALITY = re.compile(r"等于|相等|一致|相同|对上|\b(?:equal|match)\b", re.I)
EXPECT_MORE = re.compile(r"等于[^。！？\n]*(?:存值|存档|结果文件|报告)[^。！？\n]*?里的|应为|应当等于|\bshould equal\b", re.I)
FAIL = re.compile(r"应失败|被检出|必须失败|\bmust fail\b", re.I)
GOV = re.compile(r"FROZEN|REGISTRATION|SPEC", re.I)
EXEMPT = re.compile(
    r"(?:(?<![A-Za-z0-9])[vVrR]|版本\s*|version\s*)\d+(?:\.\d+)+"
    r"|(?:第\s*)?\d+(?:\.\d+)+(?:\s*、\s*\d+(?:\.\d+)+)*\s*节"
    r"|(?:§|section\s+|节号\s*)\s*\d+(?:\.\d+)+"
    r"|(?:^|\s)#{1,6}\s+\d+(?:\.\d+)+(?=\s)"
    r"|(?<!\d)\d{4}[-/.]\d{1,2}[-/.]\d{1,2}(?!\d)|\b\d{1,2}:\d{2}(?::\d{2}(?:\.\d+)?)?"
    r"|(?<![\w.])[0-9a-f]{7,64}(?:…|\.\.\.)?(?![\w.%％])|\[[CN]\d+\]", re.I)
# Periods inside decimal numbers and quoted source text are not sentence boundaries.
SENTENCE = re.compile(r'(?:“[^”\n]*”|[.](?=\d)|[^。！？!?;；.“]|[.](?!\s|$)|“)*'
                      r'(?:[。！？!?;；]|[.](?=\s|$)|$)(?:\s*\[[CN]\d+\])*')

def sentences(line):
    for m in SENTENCE.finditer(line):
        part = m.group().strip()
        if part:
            yield part

def header(prose):
    lines = []
    for line in prose.splitlines():
        if re.match(r"^\s*(?:#{2,}\s|" + chr(96)*3 + ")", line):
            break
        lines.append(line)
    return re.findall(r"^Kind:[ \t]*(.*?)[ \t]*$", "\n".join(lines), re.M)

def decimal(s):
    if not re.fullmatch(NUMBER, s):
        raise ValueError(f"invalid decimal {s!r}")
    return Decimal(s.replace("−", "-"))

def probability(s):
    pct = s.endswith(("%", "％"))
    p = decimal(s[:-1] if pct else s)
    p = p / 100 if pct else p
    if not 0 <= p <= 1:
        raise ValueError("probability must be in [0,1]")
    return p

class Review:
    def __init__(self, name, prose, action, local, read_lines):
        kinds = header(prose)
        self.m1 = len(kinds) == 1 and kinds[0] in KINDS
        self.freeze = self.m1 and kinds[0] == "freeze-request"
        self.m2 = action in ("run", "approve", "release")
        self.act = action
        self.local, self.read = local, read_lines
        self.claims, self.values, self.quotes, self.probs = {}, {}, {}, {}
        self.nonvalues = {}
        self.used = set()
        self.flags = []
        if (kinds or NAMED.search(name)) and not self.m1:
            if NAMED.search(name) or any(k in KINDS for k in kinds):
                self.flags.append("P0: missing or ambiguous Kind in header")

    def source_line(self, p, n):
        if int(n) <= 0:
            raise ValueError("positive line number required")
        return self.read(self.local(p))[int(n)-1]

    def claim(self, parts):
        cid, kind, *f = parts
        if kind == "nonacceptance" and self.m2:
            if not re.fullmatch(r"N\d+", cid) or len(f) != 1 or not f[0]:
                raise ValueError("P11: nonacceptance requires an N tag and a reason")
            return f"{cid} NONACCEPTANCE {f[0]}"
        if kind == "plan" and self.m2:
            if not re.fullmatch(r"C\d+", cid) or len(f) != 1 or not re.fullmatch(r"[\w][\w./:-]*", f[0]):
                raise ValueError("P10: plan requires a C tag and an acceptance property ID")
            return f"{cid} PLAN {f[0]}"
        if not self.m1:
            return None
        if kind == "nonvalue":
            if not re.fullmatch(r"N\d+", cid) or len(f) != 2 or not all(f):
                raise ValueError("P2: nonvalue requires an N tag, named numbers and a reason")
            names = [s.strip().translate(PRINTED_FORMS) for s in re.split("[,，]", f[0])]
            if any(s != "零" and not re.fullmatch(PRINTED_NUMBER, s) for s in names):
                raise ValueError("P2: expected comma-separated numeric literals or 零")
            self.nonvalues[cid] = names
            return f"{cid} NONVALUE {f[0]} | {f[1]}"
        if kind == "sealed":
            if not re.fullmatch(r"C\d+", cid) or len(f) != 2 or not re.fullmatch(r"[a-fA-F0-9]{64}", f[0]):
                raise ValueError("P5: sealed requires a digest and probability")
            self.probs[cid] = probability(f[1])
            return f"{cid} SEALED {f[0]} probability {f[1]}"
        if kind != "value":
            return None
        if not re.fullmatch(r"C\d+", cid) or len(f) not in (6, 7):
            raise ValueError("P1: value requires path, line, regex, literal, direction, scope [, multiplier]")
        path, n, regex, literal, direction, scope = f[:6]
        if not SCALE.fullmatch(scope) or direction not in ("exact", "point", "lower", "upper"):
            raise ValueError("P1: invalid scope or direction")
        pattern = re.compile(regex)
        hits = list(pattern.finditer(self.source_line(path, n)))
        if pattern.groups != 1 or len(hits) != 1:
            raise ValueError("P1: expected one match and one capture")
        source = decimal(hits[0].group(1))
        multiplier = decimal(f[6]) if len(f) == 7 else Decimal(1)
        if multiplier <= 0:
            raise ValueError("P1: positive multiplier required")
        written = Decimal(0) if literal == "零" else decimal(literal.rstrip("%％").rstrip())
        with localcontext() as ctx:
            ctx.prec = max(40, len(source.as_tuple().digits) + len(multiplier.as_tuple().digits)
                           + abs(written.as_tuple().exponent) + abs(source.adjusted()) + 12)
            wanted = source * multiplier
            if literal != "零" and direction != "exact":
                mode = dict(point=ROUND_HALF_UP, lower=ROUND_FLOOR, upper=ROUND_CEILING)[direction]
                wanted = wanted.quantize(Decimal(1).scaleb(written.as_tuple().exponent), rounding=mode)
        self.values[cid] = (literal, scope)
        if written != wanted:
            self.flags.append(f"P1 {cid}: source {source} x {multiplier} {direction} expects {wanted}, prose declares {literal}")
        return f"{cid} VALUE source {source} x {multiplier} {direction} expected {wanted} observed {literal} scope {scope}"

    def sentence(self, line, i, old_expect, heading):
        ct, nt = set(C_TAG.findall(line)), set(N_TAG.findall(line))
        bound = [self.claims[t] for t in sorted(ct) if t in self.claims]
        def flag(rule, message):
            self.flags.append(f"{rule} line {i}: {message} | {line}")
        if self.m2:
            plan = any(f[1] in ("plan", "output") for f in bound)
            gov = any(f[1] == "line" and GOV.search(PureWindowsPath(f[2]).name) for f in bound)
            if (old_expect.search(line) or EXPECT_MORE.search(line)) and not (plan or gov):
                flag("P10", "expectation needs output, plan or governing line")
            if FAIL.search(line):
                explained = any(t in self.claims and self.claims[t][1] == "nonacceptance" for t in nt)
                if not (plan or explained):
                    flag("P11", "failure case needs plan, output or nonacceptance")
                if re.search(r"写明|规定|列出", line) and not gov:
                    flag("P11", "attributed failure case needs governing line")
        if not self.m1:
            return
        tags = ct.intersection(self.values)
        self.used.update(tags)
        numeric_text = EXEMPT.sub(" ", line)
        literals = ["零" if s.endswith("零") else s.translate(PRINTED_FORMS)
                    for s in PROSE_LITERAL.findall(numeric_text)]
        present = set(literals)
        covered = {self.values[t][0].translate(PRINTED_FORMS) for t in tags}
        for t in sorted(nt.intersection(self.nonvalues)):
            for name in self.nonvalues[t]:
                if name not in present:
                    flag("P2", f"[{t}] named literal {name} absent")
                covered.add(name)
        for s in literals:
            if (s == "零" or "." in s or "%" in s) and s not in covered:
                flag("P2", f"uncovered literal {s}")
        tokens = [m.group().translate(PRINTED_FORMS) for m in TOKEN.finditer(numeric_text)]
        for t in sorted(tags):
            literal = self.values[t][0]
            if not (ZERO.search(line) if literal == "零" else literal.translate(PRINTED_FORMS) in tokens):
                flag("P1", f"[{t}] declared literal {literal} absent")
        if not heading and "负责人" in line and ATTR.search(line) and not OWNER_EXCEPTION.search(line):
            quotes = re.findall("“([^”]+)”", line)
            sources = [self.quotes[t] for t in ct if t in self.quotes]
            if not quotes or not sources or any(not any(q in src for src in sources) for q in quotes):
                flag("P3", "owner attribution needs verbatim quotation and matching ruling line")
        if len({self.values[t][1] for t in tags}) > 1 and EQUALITY.search(line):
            flag("P4", "equality across different scopes")
        if self.freeze and re.search(r"建议冻结|可以冻结|建议放行", line):
            candidates = re.findall(r"(?:概率\s*[为是=:：]?\s*|(?<![\d.]))(" + NUMBER + r"[%％])", numeric_text)
            candidates += re.findall(r"概率\s*[为是=:：]?\s*(" + NUMBER + r")(?![\d.%％])", numeric_text)
            if not any(probability(v) in self.probs.values() for v in candidates if 0 <= decimal(v.rstrip("%％")) <= (100 if v.endswith(("%","％")) else 1)):
                flag("P5", "recommendation needs declared probability")

    def finish(self, prose, old_expect):
        if self.freeze and len(self.probs) != 1:
            self.flags.append("P5: freeze-request requires one sealed declaration")
        if self.act in ("freeze", "push"):
            for prefix in ("WALK_", "EVIDENCE_"):
                if not any(f[1] == "sha" and PureWindowsPath(f[2]).name.startswith(prefix) for f in self.claims.values()):
                    self.flags.append(f"P9: {self.act} needs a sha claim on {prefix}*")
        if self.m1 or self.m2:
            lines = prose.splitlines()
            for i, line in enumerate(lines, 1):
                heading = re.match(r"^ {0,3}#{1,6}(?:[ \t]|$)", line) or (
                    i < len(lines) and line.strip() and re.fullmatch(r" {0,3}(?:=+|-+)[ \t]*", lines[i]))
                for part in sentences(line):
                    self.sentence(part, i, old_expect, heading)
        for t in sorted(self.values.keys() - self.used):
            self.flags.append(f"P1 {t}: value is not tagged in prose")
        return self.flags
