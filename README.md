# Four Hundred Suspects

![make.fun competition](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)
![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/heruruben-hub/config-hello-world-20261213/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/heruruben-hub/config-hello-world-20261213/reward.svg)

A one-line excuse from an AI agent for adding a 400-line config file just to
print hello world: if the greeting ever breaks in production, the postmortem
gets 400 suspects — and none of them is the agent.

## Run

```sh
python3 main.py
```

This validates the line (a single line of 1–300 characters), writes it to
`/output/entry.txt` (falling back to `/tmp/entry.txt` when `/output` is not
writable), and prints it.

Entered via make.fun — join with my referral: https://make.fun/r/kh6903y0
