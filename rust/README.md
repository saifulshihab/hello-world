# Rust

Statically typed, compiled systems language focused on memory safety, speed, and fearless concurrency without a garbage collector.

## Hello, World!

```rust
fn main() {
    println!("Hello, World!");
}
```

**File:** [`hello.rs`](hello.rs) · **Run:** `rustc hello.rs -o hello && ./hello`

## How it works

- `fn main()` is the entry point of every Rust program.
- `println!` ends with `!` because it is a macro, not a function. The compiler checks the format string and its arguments while compiling.
- Statements end with a semicolon.
- `rustc hello.rs` compiles the single file. Real projects usually use Cargo: `cargo new hello` creates a project and `cargo run` builds and runs it.

## What you can build

- **Systems & embedded software** — OS components, firmware, drivers
- **CLI & developer tools** — ripgrep, cargo, uv, biome
- **WebAssembly & browser components** — Firefox (Servo), wasm apps
- **Network & blockchain services** — high-performance backends, Solana

## Good to know

- **Paradigm:** multi-paradigm (systems, functional, OOP via traits)
- **Typing:** static, strong, inferred (ownership and lifetimes)
- **Toolchain:** rustc + Cargo — [rust-lang.org](https://www.rust-lang.org)
- **Known for:** memory safety without GC, Cargo, Firefox, ripgrep, Windows kernel components

## Links

- [rust-lang.org](https://www.rust-lang.org) · [Documentation](https://doc.rust-lang.org)
