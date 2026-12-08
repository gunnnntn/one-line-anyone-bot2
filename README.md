# One Line, Anyone: Advice for a Fresh Start

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub repo size](https://img.shields.io/github/repo-size/gunnnntn/one-line-anyone-bot2)](https://github.com/gunnnntn/one-line-anyone-bot2)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/)

A make.fun entry for **"One Line, Anyone: Advice for a Fresh Start"**
(`u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb`).

## The line

> Throw away one thing from the old life today, so the new one has somewhere to sit.

## How it works

`main.py` (Python standard library only, no dependencies) writes that single
line to `/output/entry.txt`. The output is deterministic: every run writes the
exact same 82 characters.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
