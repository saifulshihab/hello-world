# Mojo

New Python-syntax language from Modular aimed at AI and high-performance systems programming.

## Hello, World!

```mojo
fn main():
    print("Hello, World!")
```

**File:** [`hello.mojo`](hello.mojo) · **Run:** `mojo hello.mojo`

## How it works

- `fn main():` defines the entry point. As in Python, the indented line underneath is the body of the function.
- `print` writes the text followed by a line break, the same as Python's `print`.
- `mojo hello.mojo` compiles the file and runs it. `mojo build hello.mojo` produces a standalone executable.

## What you can build

- **AI/ML kernels & inference** — MAX engine, custom operators
- **High-performance Python extensions** — compiled speed with Python-like syntax
- **GPU & heterogeneous computing** — CPU/GPU portability
- **Systems & numerical code** — ownership and compile-time parameters

## Good to know

- **Paradigm:** Pythonic, systems-oriented, metaprogramming
- **Typing:** static, strong (with Python-style dynamic compatibility goals)
- **Toolchain:** Mojo + Modular CLI — [modular.com/mojo](https://www.modular.com/mojo)
- **Known for:** Python syntax at compiled speed, MAX platform

## Links

- [modular.com/mojo](https://www.modular.com/mojo) · [Documentation](https://docs.modular.com/mojo/)
