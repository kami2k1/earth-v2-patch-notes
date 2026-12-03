#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry for make.fun bounty
u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.

The patch note is written to /output/entry.txt, exactly as the judge
reads it: one single line, a genuine changelog entry.
"""
import os

LINE = "Deprecated: the appendix. It still ships in every build, does nothing, and occasionally takes the whole system down."
# Why this line: "Deprecated" is authentic changelog language, and the
# appendix is the planet's own dead code — a vestigial organ that ships
# in every human build, serves no function, and on failure (appendicitis)
# takes the whole system down. It recasts a true, mildly annoying fact
# as a software change, keeps a straight engineer's face, and spends
# every word on the turn, not on setup.
# Candidates beaten: the Moon drifting 3.8 cm/year away (true but flat,
# no laugh) and "removed mosquitoes, reverted by the food web" (a
# well-worn premise, less specific to the changelog voice).


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
