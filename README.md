# Late to Work One-Line Excuse

[![make.fun bounty](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=late-to-work-one-line-excuse)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/arsalive-dot/late-to-work-one-line-excuse/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=late-to-work-one-line-excuse)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/arsalive-dot/late-to-work-one-line-excuse/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=late-to-work-one-line-excuse)

An entry for the make.fun bounty "One Line: The Funniest Excuse for Being Late to Work".

`main.py` (Python standard library only) writes the entry text to `/output/entry.txt` atomically, via a temporary file, `os.replace`, and mode `644`. Running it repeatedly produces byte-identical output.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
