# Zig

General-purpose, statically typed systems language focused on robustness, optimality, and simplicity, with first-class C interop and comptime.

## Hello, World!

```zig
const std = @import("std");

pub fn main() void {
    std.debug.print("Hello, World!\n", .{});
}
```

**File:** [`hello.zig`](hello.zig) · **Run:** `zig run hello.zig`

## How it works

- `const std = @import("std");` imports the standard library. Names starting with `@` are built-in functions of the compiler.
- `pub fn main() void` is the public entry point. `void` means it returns nothing.
- `std.debug.print` writes formatted text to standard error, which still shows in the terminal. `.{}` is an empty list of format arguments, since the text has no placeholders.
- `zig run hello.zig` compiles and runs the file. `zig build-exe hello.zig` builds an executable.

## What you can build

- **Systems & embedded software** — kernels, firmware, OS components
- **C libraries & tooling** — `zig cc` as a cross-compiler
- **Games & graphics** — simple engines, native tools
- **Performance-critical apps** — explicit allocators, comptime metaprogramming

## Good to know

- **Paradigm:** imperative, systems, compile-time (`comptime`) metaprogramming
- **Typing:** static, strong, inferred
- **Toolchain:** Zig compiler + LLVM — [ziglang.org](https://ziglang.org)
- **Known for:** Bun JavaScript runtime, `zig cc`, no hidden control flow or allocations

## Links

- [ziglang.org](https://ziglang.org) · [Learn Zig](https://ziglang.org/learn/)
