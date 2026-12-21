# Crystal

Statically typed, compiled language with Ruby-like syntax, aiming for speed and type safety.

## Hello, World!

```crystal
puts "Hello, World!"
```

**File:** [`hello.cr`](hello.cr) · **Run:** `crystal run hello.cr`

## How it works

- Crystal looks like Ruby but is compiled and type-checked. Types are inferred, so short programs need no annotations.
- `puts` prints the text and adds a line break.
- `crystal run` compiles the file to native code and then runs it, so the first run takes a few seconds. `crystal build hello.cr` keeps the executable.

## What you can build

- **Web apps & APIs** — Lucky, Kemal, Athena
- **CLI tools** — fast native binaries with Ruby-like ergonomics
- **Network services** — chat servers, microservices
- **High-performance scripts** — replace slow Ruby/Python jobs

## Good to know

- **Paradigm:** object-oriented, multi-paradigm
- **Typing:** static, inferred, strong (no `nil` unless explicit)
- **Toolchain:** Crystal compiler — [crystal-lang.org](https://crystal-lang.org)
- **Known for:** Ruby syntax compiled to native code, compile-time macros

## Links

- [crystal-lang.org](https://crystal-lang.org) · [Documentation](https://crystal-lang.org/docs/)
