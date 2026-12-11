"""Decode a docs `export` result (JSON with base64 content) into a markdown snapshot.

Usage: python -I decode_memo_export.py <export_json_path> <out_md_path>
Finds the first string field that decodes as base64 to valid UTF-8 longer than 1000 bytes
(the exported markdown), writes it with LF line endings and prints rev, bytes and line count.
"""
import base64
import json
import sys


def walk(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield k, v
            yield from walk(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk(v)


def main():
    src, out = sys.argv[1], sys.argv[2]
    with open(src, encoding="utf-8") as f:
        data = json.load(f)
    print("rev", data.get("rev"))
    for k, v in walk(data):
        if isinstance(v, str) and len(v) > 1000:
            try:
                raw = base64.b64decode(v, validate=True)
                text = raw.decode("utf-8")
            except Exception:
                continue
            text = text.replace("\r\n", "\n")
            with open(out, "w", encoding="utf-8", newline="\n") as g:
                g.write(text)
            print("field", k, "bytes", len(raw), "lines", text.count("\n") + 1)
            return
    print("NO_BASE64_FIELD")
    sys.exit(2)


if __name__ == "__main__":
    main()
