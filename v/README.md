# V

Simple, fast, compiled language (Vlang) with Go-like syntax and safety features, targeting performance and easy builds.

## Hello, World!

```v
fn main() {
    println('Hello, World!')
}
```

**File:** [`hello.v`](hello.v) · **Run:** `v run hello.v`

## How it works

- `fn main()` is the entry point.
- `println` prints the text and a line break.
- V style uses single quotes for strings, though double quotes work as well.
- `v run hello.v` compiles the file (through C) and runs it. `v hello.v` builds an executable.

## What you can build

- **CLI tools & web services** — vweb, single-binary builds
- **Systems & cross-platform apps** — native compilation, C interop
- **Games & graphics** — `gg` library, simple 2D apps
- **Learning & prototyping** — small language, fast compile times

## Good to know

- **Paradigm:** imperative, struct-based (no classes)
- **Typing:** static, strong, inferred
- **Toolchain:** V compiler — [vlang.io](https://vlang.io)
- **Known for:** single-file builds, fast compilation, Vinix OS

## Links

- [vlang.io](https://vlang.io) · [Documentation](https://docs.vlang.io)
