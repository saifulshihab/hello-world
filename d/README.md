# D

Statically typed, compiled systems language influenced by C++, Java, C#, and Python.

## Hello, World!

```d
import std.stdio;

void main() {
    writeln("Hello, World!");
}
```

**File:** [`hello.d`](hello.d) · **Run:** `dmd hello.d && ./hello`

## How it works

- `import std.stdio;` imports the standard input/output module from Phobos, D's standard library.
- `void main()` is the entry point. When `main` returns `void`, the program exits with status 0.
- `writeln` writes its arguments followed by a line break. `write` does the same without the line break.
- `dmd hello.d` compiles the file into an executable called `hello`. `rdmd hello.d` compiles and runs it in one step.

## What you can build

- **Systems & native apps** — fast binaries with modern conveniences
- **Web services** — vibe.d, Hunt framework
- **Games & graphics** — libraries and bindings to C/C++
- **Tooling & scripting** — compile-time function evaluation, `rdmd` scripts

## Good to know

- **Paradigm:** multi-paradigm (OOP, generic, functional, procedural)
- **Typing:** static, strong
- **Toolchain:** DMD, LDC, GDC — [dlang.org](https://dlang.org)
- **Known for:** fast compiles, ranges, mixin templates, GC plus manual memory

## Links

- [dlang.org](https://dlang.org) · [Language spec](https://dlang.org/spec/spec.html)
