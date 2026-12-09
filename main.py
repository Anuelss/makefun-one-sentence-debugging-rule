#!/usr/bin/env python3
"""Emit the one-sentence debugging rule for this make.fun bounty."""

from pathlib import Path

RULE = (
    "If your second fix fails, stop patching: log the real input, value, "
    "and branch at the failure, then bisect to where it broke — never "
    "debug the program in your head."
)


def choose_destination():
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-check"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.txt"
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main():
    # Runtime gate: the bounty accepts 1-200 UTF-8 characters, not blank.
    assert 1 <= len(RULE) <= 200, f"rule length out of gate: {len(RULE)}"
    assert RULE.strip(), "rule must not be only whitespace"
    RULE.encode("utf-8")  # raises if not encodable

    target = choose_destination()
    target.write_text(RULE, encoding="utf-8")

    # Read back and verify exactly what landed on disk.
    landed = target.read_text(encoding="utf-8")
    assert landed == RULE, "entry.txt read-back does not match the rule"
    assert 1 <= len(landed) <= 200
    print(f"wrote {len(RULE)} characters to {target}")


if __name__ == "__main__":
    main()
