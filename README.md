# smoketest-echo-args

Throwaway repo for ST#10 — T2.3 validation. Delete after run.

## Usage

```bash
python src/echo_args.py arg1 arg2 arg3
# → arg1 arg2 arg3
```

`main() -> int` prints `sys.argv[1:]` space-joined followed by a newline, returns 0.

## Run tests

```bash
pytest tests/
```

## Features

- `src/echo_args.py` — echoes CLI arguments space-joined to stdout
- `--upper` flag — converts output to uppercase (pass `--upper` as first arg)
