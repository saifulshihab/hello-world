# Scheme

Minimalist Lisp dialect (standardized as R5RS/R7RS) known for its elegance, tail-call optimization, and use in education.

## Hello, World!

```scheme
(display "Hello, World!")
(newline)
```

**File:** [`hello.scm`](hello.scm) · **Run:** `guile hello.scm`

## How it works

- `display` writes a value in human-readable form, so the string appears without its quotes.
- `display` does not add a line break, so `(newline)` prints one.
- Each expression is in parentheses, with the procedure first and its arguments after it.
- `guile hello.scm` runs the file with GNU Guile, a Scheme implementation. Guile may print notes about compiling the file the first time; those go to standard error.

## What you can build

- **Interpreters & language research** — tiny cores, macro systems
- **Teaching computer science** — SICP, Structure and Interpretation of Computer Programs
- **Scripting & automation** — Guile extensions (GIMP, GnuCash)
- **Compilers & symbolic computing** — code-as-data (homoiconicity)

## Good to know

- **Paradigm:** functional, multi-paradigm, Lisp
- **Typing:** dynamic, strong
- **Toolchain:** Guile, Chez Scheme, Chicken, Racket (Scheme mode) — [scheme.org](https://www.scheme.org)
- **Known for:** SICP, tail-call optimization, minimal syntax

## Links

- [scheme.org](https://www.scheme.org) · [Guile](https://www.gnu.org/software/guile/)
