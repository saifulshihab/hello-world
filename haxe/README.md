# Haxe

Statically typed, cross-platform language that compiles to JavaScript, C++, C#, Java, Python, Lua, PHP, and more.

## Hello, World!

```haxe
class Hello {
    static function main() {
        Sys.println("Hello, World!");
    }
}
```

**File:** [`Hello.hx`](Hello.hx) · **Run:** `haxe --run Hello`

## How it works

- All Haxe code lives in classes. The class name `Hello` has to match the file name, `Hello.hx`.
- `static function main()` is the entry point.
- `Sys.println` prints the text and a line break. The `Sys` class is available on targets with a system to talk to, such as the built-in interpreter, C++, Java or Python, but not in a web browser.
- `haxe --run Hello` compiles the class and runs it straight away with Haxe's built-in interpreter.

## What you can build

- **Cross-platform games** — Heaps.io, OpenFL, HaxeFlixel, HashLink
- **Web & mobile apps** — one codebase compiled to JS or native
- **Multi-target libraries** — share logic across platforms
- **Creative coding & tools** — popular in game jams

## Good to know

- **Paradigm:** object-oriented, functional, generic
- **Typing:** static, strong, inferred
- **Toolchain:** Haxe compiler — [haxe.org](https://haxe.org)
- **Known for:** Dead Cells (Heaps.io), HaxeFlixel, HashLink VM

## Links

- [haxe.org](https://haxe.org) · [Documentation](https://haxe.org/documentation/)
