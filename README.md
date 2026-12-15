# u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9

[![make.fun · u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

Entry for the make.fun bounty "The Funniest One-Line Excuse for Being Late".

## The entry

`main.py` writes one short excuse to `/output/entry.txt`:

> Sorry I'm late, I sat on my bed to put my shoes on and woke up twenty minutes later with one shoe on.

## How it works

The program writes that single line as UTF-8 text (101 characters, inside the
1 to 140 character gate in the competition rules), sets the file mode to
`0644`, and prints the line. If `/output` is not writable it falls back to a
local `output/entry.txt`.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT. See `LICENSE`.
