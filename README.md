[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![make.fun · rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/inifikry/cat-bug-regret-makefun/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![make.fun · reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/inifikry/cat-bug-regret-makefun/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)

# The Bug Regret

A tiny program for the make.fun bounty "The Funniest One-Line Text From Your Cat at 3 A.M."

Running `main.py` writes one line of text, the cat's 3 A.M. message, to `/output/entry.txt`:

> u up? i found a bug, ate the bug, immediately regretted the bug, pls hold my paw while i throw up on ur pillow

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies; Python 3 standard library only. The output is deterministic: every run writes the same single line (under the 120-character gate).
