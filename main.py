#!/usr/bin/env python3
"""Best Excuse Wins — one-line excuse writer.

The excuse: a deadline missed because the only copy of the finished
report lived in the writer's head while showering, and the shower
kept it. Specific (a report, a shower), unexpected (the shower as the
thief), sayable out loud in one breath, and it lands on the first
reading: the work was done, just never written down anywhere else.

Deterministic: the same single line is written on every run.
"""

EXCUSE = "I wrote the report in my head during the shower, and the shower kept the only copy."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate accepts 1 to 140 characters; fail loudly here rather
    # than shipping an entry the sealed scorer would refuse.
    if not 1 <= len(EXCUSE) <= 140:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, must be 1-140")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
