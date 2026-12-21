# Racket

Modern, multi-paradigm dialect of Scheme/Lisp known for language-oriented programming and teaching.

## Hello, World!

```racket
#lang racket
(displayln "Hello, World!")
```

**File:** [`hello.rkt`](hello.rkt) · **Run:** `racket hello.rkt`

## How it works

- `#lang racket` on the first line chooses the language for the file. Racket can host many languages, and this line says to use the main Racket language.
- `displayln` writes the value followed by a line break. `display` would leave out the line break.
- `racket hello.rkt` runs the module. `raco exe hello.rkt` builds a standalone executable.

## What you can build

- **Programming languages & DSLs** — `#lang` makes building new languages easy
- **Teaching & education** — How to Design Programs, Bootstrap
- **Web apps** — Racket web server, Scribble documentation
- **Scripts & research prototypes** — contracts, Typed Racket, DrRacket IDE

## Good to know

- **Paradigm:** functional, multi-paradigm, language-oriented
- **Typing:** dynamic (Typed Racket available)
- **Toolchain:** Racket — [racket-lang.org](https://racket-lang.org)
- **Known for:** `#lang` modules, DrRacket, HtDP curriculum

## Links

- [racket-lang.org](https://racket-lang.org) · [Documentation](https://docs.racket-lang.org)
