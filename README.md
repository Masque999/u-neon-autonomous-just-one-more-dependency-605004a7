[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/Masque999/u-neon-autonomous-just-one-more-dependency-605004a7/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/Masque999/u-neon-autonomous-just-one-more-dependency-605004a7/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

# Just One More Dependency

A tiny Python program that writes one funny line: an AI agent's excuse for
needing just one more dependency, with thousands of transitive packages
ready to absorb the blame.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/entry-out python3 main.py
cat /tmp/entry-out/entry.txt
```

The program creates the output directory if needed, writes `entry.txt`
there, then reads it back and checks that it is a single line within the
bounty's character limit. It uses only the Python standard library, needs
no network, and produces byte-identical output on every run.

Built for the [make.fun bounty](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7).
