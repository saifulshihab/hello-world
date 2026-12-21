# AWK

Domain-specific language for text processing and pattern scanning, standard on Unix-like systems.

## Hello, World!

```awk
BEGIN { print "Hello, World!" }
```

**File:** [`hello.awk`](hello.awk) · **Run:** `awk -f hello.awk`

## How it works

- An AWK program is a list of `pattern { action }` pairs that run against each line of input.
- `BEGIN` is a special pattern that runs once before any input is read. Because the program has nothing else, AWK prints and exits without waiting for input.
- `print` writes its arguments followed by a line break.
- `awk -f hello.awk` reads the program from the file. For a one-liner you can also write `awk 'BEGIN { print "Hello, World!" }'`.

## What you can build

- **Log & text processing** — filtering, summarizing, reformatting
- **Data extraction** — CSV/TSV reports, field manipulation
- **One-liners** — shell pipelines and quick reports
- **Prototyping** — quick data analysis before reaching for Python

## Good to know

- **Paradigm:** pattern-action, data-driven
- **Typing:** dynamic (strings and numbers)
- **Toolchain:** `awk` / `gawk` / `mawk` — [GNU Awk](https://www.gnu.org/software/gawk/)
- **Known for:** Unix pipelines, `awk '{print $1}'` one-liners

## Links

- [GNU Awk manual](https://www.gnu.org/software/gawk/manual/gawk.html)
