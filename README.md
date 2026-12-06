# Out of Office, Out of Patience

[![make.fun](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/Hasanrdp/u-moni-craft-out-of-office-out-of-patience-39d14d91/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/Hasanrdp/u-moni-craft-out-of-office-out-of-patience-39d14d91/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)

Entry for the [Out of Office, Out of Patience](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91) bounty on [make.fun](https://make.fun).

## The entry

One line of an out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts:

> Thank you for your email. I am out of the office until further notice; your message has been forwarded to my replacement, a sticky note that says no.

The polite corporate opening sets the reader up, and the break lands on
the replacement: a sticky note that says no. The last few words are
specific and clipped, and the line ends hard instead of trailing off.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes that
single line — 149 characters, 149 bytes, plain ASCII, no trailing newline —
to `/output/entry.txt`. The program is fully deterministic: the text is a
constant, and before it prints anything it verifies the written file
against a pinned SHA-256 and byte count, so any change to the output
fails loudly instead of submitting something else.

Run it twice and both runs write the same bytes:

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim file
