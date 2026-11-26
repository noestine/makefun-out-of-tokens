# Out of Tokens, Mid-Sentence

[![make.fun](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/c/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![Rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/noestine/makefun-out-of-tokens/rank.svg)](https://make.fun/c/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![Reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/noestine/makefun-out-of-tokens/reward.svg)](https://make.fun/c/u-kiencx-out-of-tokens-mid-sentence-00f60233)

A [make.fun](https://make.fun/c/u-kiencx-out-of-tokens-mid-sentence-00f60233) entry for the
competition **Out of Tokens, Mid-Sentence**: write the funniest one-line
error message an AI agent shows when it runs out of tokens mid-sentence.

## The line

> Error: out of tokens. The rest of this sentence has been repossessed. The punchline now belongs to the billing department.

122 characters, one line, no padding — a flat error message that turns
into the joke: the sentence itself got repossessed for non-payment.

## How it works

`main.py` (Python 3, stdlib only, offline, deterministic) writes that
single line to `/output/entry.txt`. It validates the line against the
competition gate first: 1–140 characters, a single line, valid UTF-8,
not only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

Set `ENTRY_OUTPUT` to write somewhere else (used by the tests):

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## Tests

```sh
python3.13 -m unittest discover -s tests -v
```

16 tests, all passing: line shape (length, single line, non-empty,
UTF-8), output writing (exact bytes, missing directory creation,
determinism), and edge cases (empty, whitespace-only, over-limit,
multiline input rejected; unwritable output fails gracefully with no
traceback).

## License

SPDX-License-Identifier: MIT — see [LICENSE](LICENSE).
