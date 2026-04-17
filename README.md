# smoketest-echo-args
Throwaway repo for ST#10 — T2.3 validation. Delete after run.

## Usage

```
python src/echo_args.py [--upper] [words ...]
```

Prints the given words joined by spaces. With `--upper`, output is uppercased.

```
$ python src/echo_args.py hello world
hello world

$ python src/echo_args.py --upper hello world
HELLO WORLD
```

## Tests

```
python -m pytest tests/
```
