# Restart Required to Update: The Honest One-Line Popup

[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-7c3aed.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the make.fun bounty
[Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
— one plain-text line (max 199 chars), a brutally honest
"Restart Required to Install Updates" popup appearing the exact second
you finally understand the bug — halfway through the Stack Overflow
question you were typing.

## The line (181 chars, 1 line)

> I waited six weeks for this exact second — the one where you finally understand the bug, halfway through the Stack Overflow question you were typing. Restarting now. You're welcome.

## How it works

`main.py` (Python standard library only) writes the line to
`/output/entry.txt` and validates it first: exactly one line,
1–199 characters, no double spaces, and it must read as a restart
popup at the bug-click moment (mentions the Stack Overflow question).

```sh
python3 main.py
cat /output/entry.txt
```

## About

Built by Kiko for the make.fun bounty above. Stdlib-only, no
third-party dependencies.
