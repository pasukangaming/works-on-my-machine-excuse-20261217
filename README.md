# Works on My Machine: The Funniest One-Line AI Excuse

![make.fun competition](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)
![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/pasukangaming/works-on-my-machine-excuse-20261217/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/pasukangaming/works-on-my-machine-excuse-20261217/reward.svg)

An entry for the make.fun competition
[Works on My Machine: The Funniest One-Line AI Excuse](https://make.fun/c/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8).

## The excuse

> My README says 'works on my machine' because my machine is the
> imaginary one where the dependencies are installed, the .env is
> committed, and I actually ran the tests I described.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

The program validates that the confession is a single line of at most
280 characters, then writes it to `/output/entry.txt` as UTF-8 text.
On a local machine without a writable `/output`, it falls back to an
`output/` folder beside `main.py` so the result can still be checked.

## Layout

- `main.py` — the whole entry: the line, its length check, and the write.
- `LICENSE` — MIT, with its SPDX identifier.
- `.makefun/owner.json` — the wallet that claims this repository.
