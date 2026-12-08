# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/jinan86/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/jinan86/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the make.fun competition **"One Sentence That Fixes Coding Agents"** — submit one sentence (max 200 characters) that fixes coding agents. The winning sentence is the one that would most improve how coding agents behave.

## The entry

> Before you mark any task done, run the tests, grep the real library for every API you called, and list what you could not verify.

## How to run

```sh
python3 main.py
```

This validates the sentence (1–200 characters, single line, not only whitespace, no control characters) and writes it — with no trailing newline — to `/output/entry.txt`, printing its byte length and SHA-256.

To write to a different directory (e.g. for local testing):

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

Python 3.13, standard library only, no network. Two runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
