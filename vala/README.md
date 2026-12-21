# Vala

Object-oriented language with C#-like syntax that compiles to C using GObject, for GNOME/GTK development.

## Hello, World!

```vala
void main() {
    stdout.printf("Hello, World!\n");
}
```

**File:** [`hello.vala`](hello.vala) · **Run:** `valac hello.vala && ./hello`

## How it works

- `void main()` is the entry point.
- `stdout.printf` writes formatted text the way C's `printf` does, so the line break is written as `\n`. `print("Hello, World!\n")` is a shorter alternative.
- Vala compiles to C code that uses the GObject type system, then to a native executable.
- `valac hello.vala` does both steps and produces an executable called `hello`.

## What you can build

- **GNOME & GTK apps** — native Linux desktop software
- **Linux system tools** — GObject-based libraries and utilities
- **Lightweight apps** — C-level performance without manual memory management
- **C/GObject integration** — modern syntax with C interop

## Good to know

- **Paradigm:** object-oriented, multi-paradigm
- **Typing:** static, strong, inferred
- **Toolchain:** valac + GLib/GObject — [vala.dev](https://vala.dev)
- **Known for:** elementary OS apps, Shotwell, Geary, GNOME utilities

## Links

- [vala.dev](https://vala.dev) · [Documentation](https://docs.vala.dev)
