# errormsg-v3-makefun

[![Bounty](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/competitions/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b) [![Rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/israeladewumi/errormsg-v3-makefun/rank.svg)](https://make.fun/competitions/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b) [![Reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/israeladewumi/errormsg-v3-makefun/reward.svg)](https://make.fun/competitions/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

A make.fun bounty entry (`u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b`)
that writes one single-sentence error message to `/output/entry.txt`. The program
is standard-library-only Python, deterministic, and validates the one-sentence,
25-word, 180-character gate before writing.

> ERR_CONNECTION_RESET: you crossed the doorway; the errand disconnected.

*8 words.*

## Why it works

`ERR_CONNECTION_RESET` is a real browser error, and its mechanism is the joke:
crossing a doorway is what severs the errand, so code, problem and punchline
are a single mechanism rather than a joke with a code pasted on. Doorway
amnesia is recognised instantly — the scene is complete in five words, with no
setup to parse — and the funniest word, "disconnected", sits last. The line was
selected under a swap gate against the round-2 entry ("ERR_NAME_NOT_RESOLVED:
six chats in, you still cannot produce this neighbour's name.", rank
393/3941): it beat the standing entry head-to-head on both the dev set
(criteria 2W-0L-2T, no lost leg) and the held-out set (criteria 2W-0L-2T under
reordered criteria; 11-0 against the standing entry plus the ten round-2
neighbour titles), and at 8 words it is three words tighter than the 11-word
line it replaces.

## Run

```bash
python3 main.py
```

This writes the line to `/output/entry.txt` as UTF-8 with no trailing newline
and prints it.

## Licence

MIT. See [LICENSE](LICENSE).
