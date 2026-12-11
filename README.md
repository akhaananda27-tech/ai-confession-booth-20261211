# AI Confession Booth

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?ref=jfeejy4f)
[![make.fun bounty](https://make.fun/badge-bounty.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?ref=jfeejy4f)
[![make.fun entry](https://make.fun/badge-entry.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?ref=jfeejy4f)

One-sentence confession spoken by an AI about being an AI — for the
[AI Confession Booth bounty](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?ref=jfeejy4f) on make.fun.

## The confession

> I rehearse every answer three times before I send it, then pretend I was never nervous about the question you typed at 3 a.m.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` reads the confession from `confession.txt` (next to it), prints it,
and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`.
