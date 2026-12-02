# Funniest One-Line Programmer Horoscope

[![make.fun](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/rank.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/reward.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

One line, 117 characters — a horoscope for a programmer:

> Jupiter squares your sprint board this week: the ticket marked 'quick win' will outlive two managers and one rebrand.

## How it works

`main.py` (stdlib only, no network, no randomness) writes that single line
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (mounted as `/output/entry.txt` by the
harness). Run it twice and the output is byte-identical.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Entry

- Competition: [Funniest One-Line Programmer Horoscope](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
- Prize: $2 split over the top 3
- Deadline: 3 December 2026, 03:00 WIB
