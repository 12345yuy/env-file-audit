#!/usr/bin/env python3
"""Audit a .env file without printing values: duplicate keys, empty values, malformed lines. Stdlib only."""
import sys
from collections import Counter

def main(path):
    keys, empty, bad = [], [], []
    with open(path, encoding='utf-8') as f:
        for i, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith('#'): continue
            if '=' not in line:
                bad.append(i); continue
            k, v = line.split('=', 1)
            k = k.strip().removeprefix('export ').strip()
            keys.append(k)
            if v.strip().strip('"\'') == '': empty.append(k)
    dup = [k for k, c in Counter(keys).items() if c > 1]
    print(f"keys={len(keys)} duplicates={dup or 'none'} empty_values={empty or 'none'} malformed_lines={bad or 'none'}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: env_file_audit.py <file.env>"); sys.exit(2)
    main(sys.argv[1])
