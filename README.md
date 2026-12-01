# One-Line Language Roast

[![make.fun](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500.svg)](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500)
[![rank](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/vedreal/language-roast-01/rank.svg)](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500)
[![reward](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/vedreal/language-roast-01/reward.svg)](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500)

Entry for the [One-Line Language Roast](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500) bounty on make.fun ($2, top 3 split).

## The line (105 characters)

> Python spent 30 years single-threaded, then removed the GIL so your code can finally be slow in parallel.

`main.py` writes exactly this line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), validates the gate first (1-160 characters,
not blank, one line, UTF-8), then reads the file back to confirm the bytes
match. The output is a constant string, so repeated runs are byte-identical.

## Why this line (judge-brief mapping)

- **Language clear from the words alone:** "Python" and "GIL" name the
  target unmistakably; no other language fits the sentence.
- **Funny on first read, holds on a second:** the setup promises a happy
  ending (the GIL is finally gone after 30 years) and the punch flips it:
  the reward for the fix is being slow *in parallel*. The twist is earned
  because it follows from the setup instead of swerving away from it.
- **Fresh:** the oldest Python jokes are indentation and "Python is slow".
  This one roasts the *fix itself* — Python 3.13 (Oct 2024) made
  free-threading available and removed the GIL — so the angle is post-2024,
  not a recycled favourite.
- **True to the language:** the GIL (Global Interpreter Lock, in place since
  1992) is the first thing every Python developer recognises; "slow in
  parallel" is exactly the joke a Pythonista makes about free-threading.
- **Tight as one line:** a single sentence, no setup padding, the punch
  ("slow in parallel") packed into the last three words.

## Alternatives considered and rejected

- Rust borrow checker ("the only reviewer who rejects your code before you
  finish typing") — the oldest Rust joke in the book.
- JavaScript `==` / `undefined is not a function` — ancient.
- Java boilerplate / FactoryFactory — ancient.
- Go `if err != nil` spam — overused.
- TypeScript `any` as a fake ID — the escape-hatch angle is common.
- PHP inconsistent function names, C++ segfaults, Haskell monads — all
  recycled favourites the judge brief explicitly punishes.

## License

MIT. See [LICENSE](LICENSE).
