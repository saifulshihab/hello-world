# Odin

Fast, concise, statically typed compiled language aimed at modern systems and game development — a modern alternative to C.

## Hello, World!

```odin
package main

import "core:fmt"

main :: proc() {
    fmt.println("Hello, World!")
}
```

**File:** [`hello.odin`](hello.odin) · **Run:** `odin run hello.odin -file`

## What you can build

- **Games & graphics** — custom engines, raylib/sokol bindings
- **Native tools & systems** — fast builds, no external dependencies
- **Emulators & audio/video tools** — low-level control with modern ergonomics
- **Data-oriented software** — custom allocators, struct-of-arrays layouts

## Good to know

- **Paradigm:** imperative, data-oriented, procedural
- **Typing:** static, strong
- **Toolchain:** Odin compiler + LLVM — [odin-lang.org](https://odin-lang.org)
- **Known for:** creator Bill Hall (gingerBill), Jai-inspired design, strong C interop

## Links

- [odin-lang.org](https://odin-lang.org) · [Documentation](https://odin-lang.org/docs/)
