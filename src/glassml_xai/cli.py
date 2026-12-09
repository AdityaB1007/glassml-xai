"""Command-line entry point for local leakage checks."""

import argparse
import sys

from .leakage.artifacts import GlassMLError, publish_artifact
from .leakage.replay import replay_check, save_check


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise GlassMLError("invalid_input", "Invalid invocation. Use --help to see the supported syntax.")


def main(argv=None):
    parser = _Parser(prog="glassml-xai")
    category = parser.add_subparsers(dest="category", required=True).add_parser("check")
    operations = category.add_subparsers(dest="operation", required=True)
    save = operations.add_parser("save")
    save.add_argument("--cutoff", required=True)
    save.add_argument("--out", required=True)
    replay = operations.add_parser("replay")
    for option in ("check", "candidate", "timing", "report"):
        replay.add_argument(f"--{option}", required=True)

    try:
        args = parser.parse_args(argv)
        if args.operation == "save":
            save_check(cutoff=args.cutoff, out=args.out)
            return 0
        report = replay_check(check=args.check, candidate=args.candidate, timing=args.timing)
        publish_artifact(args.report, report, role="report")
        return 0 if report["verdict"] == "pass" else 1
    except GlassMLError as error:
        print(f"{error.code}: {error.message}", file=sys.stderr)
    except Exception:
        print("execution_failed: The check operation could not be completed.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
