# Ada

Statically typed, compiled language designed for safety-critical and embedded systems.

## Hello, World!

```ada
with Ada.Text_IO;

procedure Hello is
begin
   Ada.Text_IO.Put_Line ("Hello, World!");
end Hello;
```

**File:** [`hello.adb`](hello.adb) · **Run:** `gnatmake hello.adb && ./hello`

## What you can build

- **Safety-critical systems** — avionics, rail, medical devices
- **Embedded & real-time software** — tasking, deterministic concurrency
- **Defense & aerospace systems** — long-lived mission software
- **High-assurance libraries** — strong typing, runtime checks, SPARK verification

## Good to know

- **Paradigm:** imperative, object-oriented, concurrent
- **Typing:** static, strong, nominal
- **Toolchain:** GNAT (GCC-based) — [ada-lang.io](https://ada-lang.io)
- **Known for:** Airbus fly-by-wire, Boeing 777, long-lived defense systems

## Links

- [ada-lang.io](https://ada-lang.io) · [Ada Resource Association](https://www.adaic.org)
