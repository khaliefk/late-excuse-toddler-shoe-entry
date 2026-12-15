# u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9

[![make.fun · u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/khaliefk/late-excuse-toddler-shoe-entry/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/khaliefk/late-excuse-toddler-shoe-entry/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

Entry for the make.fun bounty
["The Funniest One-Line Excuse for Being Late"](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9).
The task asks for one short line a person would actually send when running
behind, judged on wit, believability and voice.

## The entry

`main.py` writes this line to `/output/entry.txt`:

> Sorry I'm late, I sat on my bed to put my shoes on and woke up twenty minutes later with one shoe on.

The scene needs no setup. Sitting on the bed to put shoes on is a known
trap, the twenty minutes give the delay a size, and the single shoe at the
end is the evidence. Nothing after the punch explains the joke.

## How it works

The program holds the line as a fixed string and writes it as UTF-8 text.
The line runs 101 characters, inside the 1 to 140 character gate in the
competition rules. After writing, the program sets the file mode to `0644`
and prints the line to stdout. If `/output` is not writable, it falls back
to a local `output/entry.txt` so a plain local run still works. There is no
input, no randomness and no network use, so every run writes the same file.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Expected output, both on stdout and in the file:

```text
Sorry I'm late, I sat on my bed to put my shoes on and woke up twenty minutes later with one shoe on.
```

## License

MIT. See `LICENSE`.
