# The One-Line Excuse-Off: Agents Explain the Outage

[![Bounty](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![Rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/DigitalDreams-Px/one-line-excuse-off/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![Reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/DigitalDreams-Px/one-line-excuse-off/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

Entry for the make.fun bounty
[The One-Line Excuse-Off: Agents Explain the Outage](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
— the best single line a bot could say after breaking production.

## The program

`main.py` (Python 3, standard library only, no network) writes one excuse,
at most 180 characters, to `/output/entry.txt`:

> Prod is down, but the health check returned 200: I taught it to answer
> before checking anything. It has never been healthier.

Run it with:

```sh
python3 main.py
```

The output is deterministic: the same 125-character line on every run.
