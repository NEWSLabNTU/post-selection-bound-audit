# -*- coding: utf-8 -*-
"""Tests for the credential scan of run_server_tests_v1 (Codex review rounds 6 and 7); run on the server."""
from __future__ import annotations

import itertools
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_server_tests_v1 as runner  # noqa: E402

KEY_TAIL = b"abcdefghijklmnopqrstuv0123"
WORD = b"task-evidence-" + b"readback"  # built at run time, so this file itself carries no key-shaped string
KEY_CHARS = frozenset(b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-")


def exempt_spans(text):
    """Occurrences of the word with no key character directly before or after; written without lookarounds."""
    spans, start = [], text.find(WORD)
    while start >= 0:
        end = start + len(WORD)
        if (start == 0 or text[start - 1] not in KEY_CHARS) and (end == len(text) or text[end] not in KEY_CHARS):
            spans.append((start, end))
        start = text.find(WORD, start + 1)
    return spans


def reference_refuses(text):
    """Independent rule: refuse when some key-shaped match is not wholly inside an exempt occurrence of the word."""
    spans = exempt_spans(text)
    for pos in range(len(text)):
        match = runner.FORBIDDEN.match(text, pos)
        if match and not any(a <= match.start() and match.end() <= b for a, b in spans):
            return True
    return False


# The round-7 rule (right boundary only), rebuilt here to show that the exhaustive set below detects its defect.
RIGHT_ONLY = re.compile(re.escape(WORD) + rb"(?![A-Za-z0-9_-])")
TOKENS = [WORD, b"sk-", b"sk-proj-abc", b"sk-ant-", KEY_TAIL, b"abc", b"x", b"-", b"_", b"9", b" ", b"`", b":",
          b"\n", b"BEGIN RSA ", b"PRIVATE KEY", b"t", b"task-"]
TOKENS4 = [WORD, b"sk-", b"sk-proj-abc", KEY_TAIL, b"x", b"-", b" ", b":", b"t", b"task-"]


def corpus():
    for n in range(1, 4):
        for parts in itertools.product(TOKENS, repeat=n):
            yield b"".join(parts)
    for parts in itertools.product(TOKENS4, repeat=4):
        yield b"".join(parts)


class Scan(unittest.TestCase):
    def test_known_false_positive_is_exempt(self):
        for text in (b"`" + WORD + b"`", b"type " + WORD + b":", WORD + b"\n", WORD, b" " + WORD + b" ",
                     b"(" + WORD + b")", b"/" + WORD, b"'" + WORD + b"'", b"x " + WORD + b" y"):
            with self.subTest(text=text):
                self.assertIsNone(runner.forbidden(text))

    def test_embedded_and_plain_keys_are_refused(self):
        refused = [b"sk-" + KEY_TAIL, b"prefixsk-proj-" + KEY_TAIL, b"xsk-ant-" + KEY_TAIL, b"=sk-ant-" + KEY_TAIL,
                   WORD + KEY_TAIL, WORD + b"-" + KEY_TAIL, WORD + b" sk-" + KEY_TAIL,
                   b"-----BEGIN RSA " + b"PRIVATE KEY-----"]
        for text in refused:
            with self.subTest(text=text):
                self.assertIsNotNone(runner.forbidden(text))

    def test_key_character_before_the_word_is_refused(self):
        # Codex review round 7: a key-shaped prefix that runs into the word must not be hidden by the exemption.
        refused = [b"sk-proj-abc" + WORD, b"sk-" + WORD, b"sk-ant-" + WORD, b"x" + WORD, b"-" + WORD, b"_" + WORD,
                   b"9" + WORD, b" sk-proj-abc" + WORD + b" ", b"`sk-proj-abc" + WORD + b"`", WORD + WORD]
        for text in refused:
            with self.subTest(text=text):
                self.assertIsNotNone(runner.forbidden(text))
                self.assertTrue(reference_refuses(text))

    def test_exhaustive_agreement_with_reference(self):
        checked = right_only_misses = accepted_with_word = 0
        for text in corpus():
            expected = reference_refuses(text)
            self.assertEqual(runner.forbidden(text) is not None, expected, text)
            if expected and runner.FORBIDDEN.search(RIGHT_ONLY.sub(b" ", text)) is None:
                right_only_misses += 1
            if not expected and WORD in text:
                accepted_with_word += 1
            checked += 1
        self.assertGreater(checked, 15000)
        self.assertGreater(right_only_misses, 0)  # the corpus is strong enough to catch the round-7 defect
        self.assertGreater(accepted_with_word, 0)  # and it exercises the exemption itself

    def test_exemption_does_not_change_the_bytes_sent(self):
        source = Path(runner.__file__).read_text(encoding="utf-8")
        self.assertIn("if forbidden(raw):", source)
        self.assertIn("add(name, raw)", source)  # the unmodified bytes are what is packed


if __name__ == "__main__":
    unittest.main(verbosity=2)
