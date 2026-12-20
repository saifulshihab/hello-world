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
