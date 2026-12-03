# Funniest Late Excuse — One Sentence

[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![Rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/laithzz21/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![Reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/laithzz21/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

A one-sentence entry for the funniest excuse for arriving late to a meeting, written within the 199-character limit.

## Entry

> Sorry I'm late — my GPS rerouted me through my childhood and I got grounded for a week on the way back.

## What main.py does

`main.py` holds the entry text, validates that it is non-empty, on one line, within the character limit, free of surrounding whitespace, tabs, double spaces and control characters, and exactly one sentence. It then writes the entry plus a trailing newline to `$MAKEFUN_OUTPUT` if set, otherwise to `/output/entry.txt` if `/output` exists, otherwise to `./output/entry.txt`, and reads the file back to verify it matches byte for byte.

## How to run

```bash
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
