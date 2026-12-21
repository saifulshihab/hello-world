# Common Lisp

Standardized dialect of Lisp, homoiconic and multi-paradigm, known for interactive development and powerful macros.

## Hello, World!

```lisp
(format t "Hello, World!~%")
```

**File:** [`hello.lisp`](hello.lisp) · **Run:** `sbcl --script hello.lisp`

## How it works

- `format` is Common Lisp's formatted-output function. Its first argument, `t`, sends the output to standard output.
- `~%` inside the string is a format directive that prints a line break.
- `sbcl --script` runs the file with Steel Bank Common Lisp and exits when it reaches the end, without opening the interactive prompt or printing a banner.

## What you can build

- **AI & symbolic computing** — expert systems, planning, NLP research
- **Rapid prototyping** — REPL-driven development with live code updates
- **Domain-specific languages** — macros for custom syntax
- **Web apps** — Hunchentoot, Woo, Caveman2

## Good to know

- **Paradigm:** multi-paradigm (functional, procedural, OOP via CLOS, macros)
- **Typing:** dynamic, strong
- **Toolchain:** SBCL, CCL, ECL, Clasp — [sbcl.org](https://www.sbcl.org)
- **Known for:** macros, CLOS, interactive debugging, ITA Software (travel search)

## Links

- [Common Lisp HyperSpec](https://www.lispworks.com/documentation/HyperSpec/Front/index.htm) · [SBCL](https://www.sbcl.org)
