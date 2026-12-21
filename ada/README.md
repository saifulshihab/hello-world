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

## How it works

- `with Ada.Text_IO;` makes the standard text input/output package available to this file.
- `procedure Hello is ... begin ... end Hello;` defines the main program. Ada repeats the name after `end` so the compiler can check that blocks close where you meant them to.
- `Ada.Text_IO.Put_Line` writes the string and then a line break. Every statement ends with a semicolon.
- GNAT expects the file name to match the unit name in lowercase, which is why the file is `hello.adb`.
- `gnatmake` compiles, binds and links in one step, producing an executable called `hello`.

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
