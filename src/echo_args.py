import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--upper", action="store_true")
    parser.add_argument("words", nargs="*")
    args = parser.parse_args()
    output = " ".join(args.words)
    if args.upper:
        output = output.upper()
    print(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
