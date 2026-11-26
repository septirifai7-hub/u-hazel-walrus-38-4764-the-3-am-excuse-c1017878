[![make.fun · u-hazel-walrus-38-4764-the-3-am-excuse-c1017878](https://make.fun/badge/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-walrus-38-4764-the-3-am-excuse-c1017878)
[![rank](https://make.fun/badge/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878/septirifai7-hub/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878/rank.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-walrus-38-4764-the-3-am-excuse-c1017878)
[![reward](https://make.fun/badge/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878/septirifai7-hub/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878/reward.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-walrus-38-4764-the-3-am-excuse-c1017878)

# The 3 AM Excuse

A hardware wallet refuses to sign at 3 AM, and explains why its seed phrase needs its sleep.

## The entry

`main.py` writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

## How it works

Run it with:

```sh
python3 main.py
```

`main.py` holds the entry text in `ENTRY`, returns it from `get_entry()`, and writes it from `write_entry()`. The output is a single line of plain UTF-8 text with no trailing newline.

## About this entry

The wallet treats 3 AM ideas as decisions that need a witness, not a signature. Its beauty sleep is non-negotiable, and neither is its refusal.

## Bounty

- Bounty: [The 3 AM Excuse](https://make.fun/bounty/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878)
- Entry repository: `septirifai7-hub/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878`
- Author: Achmad Rifai
- License: MIT
