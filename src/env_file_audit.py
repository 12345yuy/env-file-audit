#!/usr/bin/env python3
"""Audit a .env file without printing values: duplicate keys, empty values, malformed lines. Stdlib only."""

def parse_env(text):
    """Pure: parse .env text, return (keys, empty_keys, malformed_line_numbers). Values are never returned."""
    keys, empty, bad = [], [], []
    for i, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            bad.append(i); continue
        k, v = line.split("=", 1)
        k = k.strip().removeprefix("export ").strip()
        keys.append(k)
        if v.strip().strip('"\'') == "":
            empty.append(k)
    return keys, empty, bad

def find_duplicates(keys):
    seen, dup = set(), []
    for k in keys:
        if k in seen and k not in dup:
            dup.append(k)
        seen.add(k)
    return dup

def main(path):
    with open(path, encoding="utf-8") as f:
        keys, empty, bad = parse_env(f.read())
    print(f"keys={len(keys)} duplicates={find_duplicates(keys) or 'none'} empty_values={empty or 'none'} malformed_lines={bad or 'none'}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("usage: env_file_audit.py <file.env>"); sys.exit(2)
    main(sys.argv[1])
