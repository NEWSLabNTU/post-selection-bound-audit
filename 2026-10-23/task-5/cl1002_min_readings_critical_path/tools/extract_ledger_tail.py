"""Extract the ledger tail starting at a marker from a saved Drive read_file_content JSON.

Usage: python -I extract_ledger_tail.py <json_path> <marker> <out_path>
Writes the text from the LAST occurrence of <marker> to the end, UTF-8, LF.
Prints total length, marker offset, and output length.
"""
import json
import sys


def main():
    src, marker, out = sys.argv[1], sys.argv[2], sys.argv[3]
    with open(src, encoding="utf-8") as f:
        data = json.load(f)
    text = data["fileContent"]
    idx = text.rfind(marker)
    print("total_chars", len(text))
    print("marker_offset", idx)
    if idx < 0:
        print("MARKER_NOT_FOUND")
        sys.exit(2)
    # back up to the start of the line containing the marker
    line_start = text.rfind("\n", 0, idx) + 1
    tail = text[line_start:]
    header = ("Ledger (Google Doc 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU) tail from the last line containing "
              + repr(marker) + " to the end, Drive read_file_content text, unchanged.\n\n")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(header + tail)
    print("out_chars", len(header + tail))


if __name__ == "__main__":
    main()
