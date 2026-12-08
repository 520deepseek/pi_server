# Pi Search

A web tool that finds any numeric string inside the first **10,000,000 decimal digits of pi**, and tells you where it appears.

Type a birthday, a phone number, anything numeric - you get back how many times it occurs and every position, counted from the decimal point.

## Why

"Is my birthday in pi?" is a question almost everyone asks once, and doing it by hand is impossible. This answers it in under a second.

## How it works

```
diy.py            Bottle app - the entire backend
frontend.html     Single-page UI, hand-written, no framework
requirements.txt  bottle
secret2.txt       pi to 10,000,000 places (~10 MB)
```

- `secret2.txt` is read once at startup and kept in memory.
- The page is one HTML file; results are injected into a `<!--zwf-->` placeholder.
- Counting uses `str.count()`; every match is walked with `str.find()`, advancing past each hit so matches never overlap.
- Up to 1,000 positions are shown, with the elapsed time.

All of it is plain string matching in CPython - the C-level `find` is fast enough that no index is needed.

## Run locally

```
pip install -r requirements.txt
python diy.py     # http://127.0.0.1:8080
```

`PORT=5000 python diy.py` to change the port.

## Limitations

- 10 million digits, not all of pi: "not found" means not within the first ten million places.
- Non-overlapping counts: `11` in `111` counts once.
- Positions are counted from the first digit after the decimal point.
- Digits only - letters and punctuation are rejected.
- Only the first 1,000 matches are shown.

## License

MIT
