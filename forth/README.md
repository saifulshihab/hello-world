# Forth

Stack-based, extensible language used in embedded systems and famously in spaceflight software.

## Hello, World!

```forth
.( Hello, World!) CR bye
```

**File:** [`hello.fs`](hello.fs) · **Run:** `gforth hello.fs`

## How it works

- Forth reads its input as words separated by spaces and runs each one as it arrives.
- `.(` prints everything up to the closing `)` straight away. The space after `.(` matters, because `.(` is a word of its own.
- `CR` prints a line break.
- `bye` exits Gforth. Without it, Gforth would run the file and then stay open at its interactive prompt.
- Forth words are case-insensitive in Gforth, so `cr` and `CR` are the same word.

## What you can build

- **Embedded & firmware** — tiny footprint, bootloaders, hardware bring-up
- **Space & instrumentation** — Open Firmware, spacecraft payloads
- **Interpreters & VMs** — Forth is its own extensible interpreter
- **Retro computing & hobbyist CPUs** — homebrew computers

## Good to know

- **Paradigm:** stack-based, concatenative, extensible
- **Typing:** untyped (stack cells)
- **Toolchain:** Gforth — [gforth.org](https://gforth.org)
- **Known for:** Open Firmware (PowerPC Macs, Sun), space applications, minimalism

## Links

- [Forth Interest Group](https://www.forth.org) · [Gforth](https://gforth.org)
