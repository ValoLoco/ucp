"""CLI: python -m ucp_verifier <fixture-or-input.json>

Input JSON: {"record": {...}, "predecessor": {...}?, "bundle": [...]?,
"policy": {...}?, "evidence": {...}?}. Prints the result object.

Options:
  -h, --help     Show this help message and exit
  -v, --version  Show version and exit
"""

import json
import sys

from .verify import verify_record

VERSION = "0.1.0"


def main(argv: list[str]) -> int:
    if len(argv) >= 2 and argv[1] in ("-v", "--version"):
        sys.stdout.write(f"ucp_verifier {VERSION}\n")
        return 0
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        sys.stderr.write(__doc__)
        return 0 if argv[1] in ("-h", "--help") else 2

    path = argv[1]
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except FileNotFoundError:
        sys.stderr.write(f"error: input file not found: {path}\n")
        return 2
    except json.JSONDecodeError as exc:
        sys.stderr.write(f"error: invalid JSON in {path}: {exc.msg} at line {exc.lineno}, column {exc.colno}\n")
        return 2

    result = verify_record(
        data.get("record"),
        predecessor=data.get("predecessor"),
        bundle=data.get("bundle", []),
        policy=data.get("policy"),
        evidence=data.get("evidence"),
    )
    print(json.dumps(result, indent=2))
    return {"valid": 0, "indeterminate": 3, "invalid": 1}[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
