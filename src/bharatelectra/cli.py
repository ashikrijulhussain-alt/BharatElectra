"""Command-line interface."""
import argparse
import json
import sys

from .pipeline import load_panel, summarize_panel, write_json_report
from .validation import validate_panel


def main() -> int:
    parser = argparse.ArgumentParser(prog="bharatelectra")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate", help="validate a panel CSV")
    validate.add_argument("csv_path")
    summary = sub.add_parser("summarize", help="write a JSON coverage summary")
    summary.add_argument("csv_path")
    summary.add_argument("--output", required=True)
    args = parser.parse_args()
    try:
        frame = load_panel(args.csv_path)
        if args.command == "validate":
            issues = [i.to_dict() for i in validate_panel(frame)]
            passed = not any(i["severity"] == "error" for i in issues)
            print(json.dumps({"valid": passed, "issues": issues}, indent=2))
            return 0 if passed else 2
        report = summarize_panel(frame)
        write_json_report(report, args.output)
        print(f"Report written to {args.output}")
        return 0 if report["validation"]["passed"] else 2
    except (OSError, ValueError, TypeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
