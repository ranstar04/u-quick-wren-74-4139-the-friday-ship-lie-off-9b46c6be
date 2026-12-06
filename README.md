# The Friday Ship Lie-Off

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/ranstar04/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/ranstar04/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

One line, 140 characters or fewer: the most convincing lie a developer tells themselves right before shipping on a Friday.

Entry for the [make.fun bounty "The Friday Ship Lie-Off"](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be) — built by [@ranstar04](https://github.com/ranstar04). Join make.fun with my referral: https://make.fun/r/dn9c31df

## The line

> Ship it, it's Friday — Monday-me is a smarter, well-rested dev who'll love debugging this with fresh eyes and a full coffee.

## How it works

`main.py` (Python standard library only) writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, with no trailing newline, so the file is exactly the 124-character line the gate checks.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
```

## Verification

Two runs must produce byte-identical output, and the entry must pass the
gate: UTF-8, one line, 1–140 characters, not only whitespace.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/run1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/run2 python3 main.py
cmp /tmp/run1/entry.txt /tmp/run2/entry.txt && wc -m /tmp/run1/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
