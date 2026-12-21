# OCaml

Statically typed, functional-first language with a powerful module system, type inference, and fast native code.

## Hello, World!

```ocaml
print_endline "Hello, World!"
```

**File:** [`hello.ml`](hello.ml) · **Run:** `ocaml hello.ml`

## How it works

- `print_endline` prints a string followed by a line break.
- OCaml calls functions without parentheses: the argument just follows the function name.
- `ocaml hello.ml` runs the file with the interpreter. `ocamlopt hello.ml -o hello` compiles it to a native executable.

## What you can build

- **Compilers & formal verification** — Coq/Rocq, Frama-C, static analyzers
- **Financial & trading systems** — Jane Street's stack (Core, Async)
- **Web & network services** — Dream, Lwt, MirageOS unikernels
- **Language tooling & DSLs** — lexers, parsers, interpreters

## Good to know

- **Paradigm:** multi-paradigm (functional, imperative, OOP)
- **Typing:** static, strong, inferred (Hindley–Milner + modules/functors)
- **Toolchain:** OCaml compiler, opam, dune — [ocaml.org](https://ocaml.org)
- **Known for:** Jane Street, Coq/Rocq, MirageOS, fast native code

## Links

- [ocaml.org](https://ocaml.org) · [Documentation](https://ocaml.org/docs/)
