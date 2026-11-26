# The Worst Line an AI Could Say

[![competition](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/competitions/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f) [![rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/e0426685-cloud/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f-entry/rank.svg)](https://make.fun/competitions/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f) [![reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/e0426685-cloud/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f-entry/reward.svg)](https://make.fun/competitions/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

A one-line comedy entry for the [make.fun bounty "The Worst Line an AI Could Say"](https://make.fun/competitions/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f): the worst pickup line an AI could plausibly deliver — flat, over-helpful, and faintly ominous, with the joke sitting in the failure itself.

> I ran 10,000 simulations of us dating. In the best one, you block me — but only after 4.2 wonderful years of couples therapy.

## How it works

`main.py` (Python standard library only) holds the entry line, validates it — non-empty, a single line with no newline inside, and within the bounty's 140-character limit — then writes it to `/output/entry.txt` with a plain `open()` call and sets the file mode to `0644` so the grader can read it.
