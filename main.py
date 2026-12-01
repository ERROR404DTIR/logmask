#!/usr/bin/env python3
"""Redact common sensitive values from text logs without changing line structure."""
import argparse, json, re, sys
from pathlib import Path

BUILTINS = [
    ("EMAIL", r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"),
    ("IPV4", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    ("BEARER", r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]+"),
    ("JWT", r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"),
    ("GITHUB_TOKEN", r"\bgh[pousr]_[A-Za-z0-9_]{20,}\b"),
    ("AWS_KEY", r"\bAKIA[0-9A-Z]{16}\b"),
]

def redact(text, extra_rules=None):
    for label, pattern in BUILTINS:
        text = re.sub(pattern, lambda _m, tag=label: f"<{tag}>", text)
    for rule in extra_rules or []:
        text = re.sub(rule["pattern"], lambda _m, tag=rule["name"]: f"<{tag}>", text)
    return text

def self_test():
    sample = "user=alice@example.com ip=192.0.2.4 Authorization: Bearer abc.def"
    clean = redact(sample)
    assert "alice@example.com" not in clean and "192.0.2.4" not in clean and "abc.def" not in clean
    assert redact("id=42", [{"name": "ID", "pattern": r"id=\d+"}]) == "<ID>"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-", help="file path or - for stdin")
    ap.add_argument("-o", "--output", help="output file; defaults to stdout")
    ap.add_argument("--rules", help="JSON array of {name, pattern} rules")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        self_test()
        print("logmask self-test: PASS")
        return
    try:
        rules = json.loads(Path(args.rules).read_text(encoding="utf-8")) if args.rules else []
        if not isinstance(rules, list):
            raise ValueError("rules file must contain a JSON array")
        for rule in rules:
            if not isinstance(rule, dict) or not rule.get("name") or not rule.get("pattern"):
                raise ValueError("each rule needs name and pattern")
            re.compile(rule["pattern"])
        source = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8", errors="replace")
        result = redact(source, rules)
        if args.output:
            Path(args.output).write_text(result, encoding="utf-8")
        else:
            sys.stdout.write(result)
    except (OSError, ValueError, json.JSONDecodeError, re.error) as exc:
        ap.error(str(exc))

if __name__ == "__main__":
    main()
