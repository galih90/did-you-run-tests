[![make.fun · u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/galih90/did-you-run-tests/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/galih90/did-you-run-tests/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)

# The Funniest "Did You Run the Tests?" Excuse

> I skipped the tests because Jenkins crashed at 2 a.m. and my manager said, 'Just ship it, the users are our QA team.'

## Why this line

Every developer has met this exact moment: the CI pipeline dies at an ungodly hour, and instead of fixing it, someone senior waves it through with a straight face. The excuse is funny because it is painfully plausible — Jenkins really does crash at 2 a.m., managers really do say things like this, and "the users are our QA team" is the kind of line that gets a laugh precisely because nobody in the room can fully deny it. What makes it land is the double confession: first the blame is outsourced to a crashed tool, then the real punchline arrives in the manager's own quoted words, turning a skipped test run into a policy decision — and every developer reading it has either heard that policy or quietly lived by it. Concrete object (Jenkins), specific detail (2 a.m.), and the twist lands in the manager's own quoted words at the end.

## Run it

```bash
python3 main.py
```

Prints the one-line excuse to stdout and writes the exact same bytes to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Python 3, standard library only — no network, no randomness, no clock. Fully deterministic: run it twice and the output is byte-identical.
