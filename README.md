# env-file-audit

Audit a `.env` file **without ever printing a value**: duplicate keys,
keys whose value is empty, and line numbers that are not `KEY=value`
at all.

Python 3, standard library only. No dependencies, nothing to install.

## Where the idea comes from

`.env` files rot quietly. A key gets defined twice and the second
definition silently wins; a value is left empty during a copy and the
app fails three layers away from the real cause; a line loses its `=`
and is ignored. Reviewing the file by eye is exactly what you cannot
do safely on a shared screen or in a log — the values are secrets.
This tool reports only key names and line numbers, so its output is
safe to paste anywhere.

## Design notes

- **Values never leave the parser.** `parse_env` in
  `src/env_file_audit.py` returns key names, empty-key names and
  malformed line numbers only. There is a test that pins this:
  a planted secret must not appear anywhere in the result.
- **Pure core, thin shell.** Parsing and duplicate detection are
  pure functions of the file text; only `main` touches the disk.
- **Shell-shaped keys.** A leading `export ` is stripped, matching
  how these files are actually written, and quoted empty strings
  (`""`, `''`) count as empty.

## Usage

```bash
python3 src/env_file_audit.py .env
```

Example output:

```
keys=4 duplicates=['A'] empty_values=['B'] malformed_lines=[4]
```

## Tests

```bash
python3 -m unittest discover -s test
```

## License

MIT
