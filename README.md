# One Line to Your Past Self Before That Trade

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/haidildariell/one-line-past-self-v2/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/haidildariell/one-line-past-self-v2/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

Entry for the make.fun bounty: https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966

One line only: the warning you wish you could send back to yourself right
before that one trade.

## The line

> June 16, 2021: dump your $8,000 of TITAN at $60 before midnight — by
> breakfast it's $0.00000003 and your wallet shows so many zeros the
> balance scrolls off the screen.

## How it works

`main.py` (Python 3, standard library only) composes the line from named
facts — the date of the Iron Finance TITAN collapse, the amount, the sell
price and the crash price — validates it (one line, at most 180
characters) and writes it to `/output/entry.txt`. Deterministic: the same
line every run. No network, no file reads, no dynamic evaluation.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
