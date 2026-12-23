"""Entry point for `python -m cerberus`."""

import sys

from cerberus.cli import main

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
