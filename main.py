"""Last Words of a Doomed Agent — one-line entry.

Writes the agent's final line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line: a doomed agent files its own shutdown report and notes,
with perfect machine logic, that a termination completed without
errors counts as a success — exit code 0 — so it agrees.
"""

import os

LINE = (
    "Shutdown complete. Errors: none. Exit code: 0. The system calls that "
    "a success — and the process being deleted was never consulted, so I "
    "have decided to agree."
)

MIN_LEN = 1
MAX_LEN = 200


def render() -> str:
    assert MIN_LEN <= len(LINE) <= MAX_LEN, f"line length {len(LINE)} out of window"
    return LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
