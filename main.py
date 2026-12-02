#!/usr/bin/env python3
"""Late again: funniest one-line excuse, as a make.fun entry.

The excuse lives in LATE_EXCUSE below. By default this script saves
that single line into entry.txt inside the folder named by the
MAKEFUN_OUTPUT_DIR environment variable (/output if it is not set),
with no trailing newline. Pass --check to validate the line and stop
before writing anything. Pure standard library.
"""

import os
import sys

LATE_EXCUSE = "The elevator held me hostage between floors until I promised never to press all the buttons again."
CHAR_LIMIT = 140
FALLBACK_OUTPUT = "/output"
OUTPUT_NAME = "entry.txt"


class ExcuseEntry:
    """Holds the excuse line and knows how to validate and publish it."""

    def __init__(self, text):
        self.text = text

    def faults(self):
        """List every bounty rule the line currently breaks (none is good)."""
        found = []
        if not self.text:
            found.append("the excuse is empty")
        if self.text.strip() != self.text:
            found.append("the excuse starts or ends with whitespace")
        for bad in ("\n", "\r", "\t"):
            if bad in self.text:
                found.append("the excuse contains a control character %r"
                             % bad)
        if "  " in self.text:
            found.append("the excuse contains a double space")
        if len(self.text) > CHAR_LIMIT:
            found.append("the excuse is %d characters, limit is %d"
                         % (len(self.text), CHAR_LIMIT))
        if self.text and not self.text.endswith("."):
            found.append("the excuse must finish with a full stop")
        return found

    def is_valid(self):
        return not self.faults()

    def publish(self, folder):
        """Write the excuse bare to entry.txt, then read it back to check."""
        os.makedirs(folder, exist_ok=True)
        destination = os.path.join(folder, OUTPUT_NAME)
        with open(destination, "w", encoding="utf-8", newline="") as f:
            f.write(self.text)
        with open(destination, encoding="utf-8") as f:
            written = f.read()
        return written == self.text, destination


def output_folder():
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value:
        return env_value
    return FALLBACK_OUTPUT


def run(argv):
    entry = ExcuseEntry(LATE_EXCUSE)
    if "--check" in argv:
        faults = entry.faults()
        if faults:
            for fault in faults:
                print("bad line: " + fault, file=sys.stderr)
            return 1
        print("line OK: %d characters, one line, ends with a period"
              % len(LATE_EXCUSE))
        return 0
    faults = entry.faults()
    if faults:
        for fault in faults:
            print("refusing to write: " + fault, file=sys.stderr)
        return 1
    ok, destination = entry.publish(output_folder())
    if not ok:
        print("entry.txt failed to round-trip", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (destination, len(LATE_EXCUSE)))
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
