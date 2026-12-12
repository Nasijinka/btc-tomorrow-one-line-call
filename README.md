# BTC Tomorrow: One-Line Call

[![make.fun competition](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Nasijinka/btc-tomorrow-one-line-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Nasijinka/btc-tomorrow-one-line-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

Entry for the make.fun competition
[BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76).

`main.py` (Python 3.13, standard library only) assembles the call from its
dated price, catalyst, and stance, validates it against the competition
gate (a single line of 1-160 characters), and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It is
deterministic: no network, no clock, no randomness.

## The call

BTC was trading near $47,447 on 2026-12-12 (day high $47,647, prior close
$46,610) with extreme-fear sentiment after a sharp multi-day selloff, while
spot Bitcoin ETFs still took in money. The entry calls a short squeeze
through the day high into a $47,980 close on Dec 13: exact price, one
catalyst with numbers, unambiguous long direction, high conviction.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
