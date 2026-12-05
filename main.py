#!/usr/bin/env python3
"""Entry for make.fun bounty "The Pettiest Line a Program Ever Delivered".

Prints the one-line entry exactly as submitted.
Deterministic, no network access, no file reads.
"""

LINE = "My password manager autofilled my old password into the 'new password' field \u2014 then congratulated me on changing it."

if __name__ == "__main__":
    print(LINE)
