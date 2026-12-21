# Nim

Statically typed, compiled systems language with Python-like syntax, macros, and flexible memory management.

## Hello, World!

```nim
echo "Hello, World!"
```

**File:** [`hello.nim`](hello.nim) · **Run:** `nim r hello.nim`

## How it works

- `echo` prints its arguments followed by a line break.
- Parentheses are optional for this call, so `echo("Hello, World!")` means the same thing.
- Nim compiles to C and then to native code. `nim r` (short for `nim compile --run`) does both and runs the result; the compiled files go in a cache folder.

## What you can build

- **Native CLI tools & services** — fast single binaries
- **Systems & embedded programming** — ARC/ORC memory management, C interop
- **Web & game development** — Jester, Karax, Nimble packages
- **Cross-compiled apps** — compile to C, C++, or JavaScript

## Good to know

- **Paradigm:** multi-paradigm (imperative, OOP, functional, macros)
- **Typing:** static, strong, inferred
- **Toolchain:** Nim compiler + C backend — [nim-lang.org](https://nim-lang.org)
- **Known for:** Python-like syntax, compile-time metaprogramming, small binaries

## Links

- [nim-lang.org](https://nim-lang.org) · [Documentation](https://nim-lang.org/docs/)
