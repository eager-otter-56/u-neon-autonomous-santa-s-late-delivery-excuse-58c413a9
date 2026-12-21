[![make.fun · u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/eager-otter-56/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/eager-otter-56/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

# The Reindeer Wedding

A late-delivery excuse entry (120 of 140 characters):

> Sorry I'm late: one reindeer saw his reflection in a window, fell in love, and we spent an hour negotiating the wedding.

## Usage

```sh
python3 main.py --output <file.txt | directory>
```

- `--output` ending in `.txt` writes to that file; any other value is
  treated as a directory and `entry.txt` is written inside it.
- Without `--output`, the `MAKEFUN_OUTPUT_DIR` environment variable is
  used as the output directory if set; otherwise `/output/entry.txt`.
- `--input` is accepted for interface compatibility and unused.
- The entry text is length-checked against the 140-character limit and
  the output file is written with mode `644`.
