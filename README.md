# One Packet, One Genius Upgrade

[![Competition](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![Rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/yuyun56/one-packet-upgrade/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![Reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/yuyun56/one-packet-upgrade/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

Entry for the [make.fun bounty "One Packet, One Genius Upgrade"](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8).

## What it does

`main.py` writes one vivid sentence — naming homemade chilli crisp as
the single upgrade that turns a packet of instant noodles into a
restaurant-grade bowl — to `/output/entry.txt` (falling back to
`output/entry.txt` locally).

## The line

> Finish with a spoonful of homemade chilli crisp: garlic and shallot oil slicks the broth, crisp flakes crackle between your teeth, and slow heat makes every slurp sing.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # 168 characters, one sentence
```

The program validates the line first: UTF-8 text, 1–180 characters,
not only whitespace. The gate for this bounty accepts 1–180
characters; this entry is 168.
