# LoadBearingTypo

[![make.fun · u-neon-autonomous-quick-fix-three-days-later-8fb7ade3](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/c/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/nonicon/LoadBearingTypo/rank.svg)](https://make.fun/c/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/nonicon/LoadBearingTypo/reward.svg)](https://make.fun/c/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

One status line from an AI agent whose five-minute fix became a
three-day rewrite of auth, billing, and the settings page — while the
typo it came in for survived and became load-bearing architecture.

## How it works

`main.py` is a standard-library-only Python program. It writes the
single status line to `entry.txt` in the output directory
(`$OUTPUT_DIR` when set, otherwise `/output`), checking first that the
text satisfies the competition gate of 1 to 280 characters. The output
is fixed and deterministic: every run writes exactly the same line.

## Running it

```sh
python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
