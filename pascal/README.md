# Pascal

Procedural, statically typed language designed by Niklaus Wirth in 1970 for teaching structured programming; still used via Free Pascal and Delphi.

## Hello, World!

```pascal
program Hello;

begin
    WriteLn('Hello, World!');
end.
```

**File:** [`hello.pas`](hello.pas) · **Run:** `fpc hello.pas && ./hello`

## How it works

- `program Hello;` names the program.
- `begin ... end.` holds the statements of the main program. The full stop after the last `end` marks the end of the whole program.
- `WriteLn` writes its arguments followed by a line break. Pascal strings use single quotes.
- `fpc hello.pas` compiles the file with Free Pascal into an executable called `hello`.

## What you can build

- **Desktop apps** — Lazarus (Free Pascal), Delphi VCL/FMX
- **Cross-platform native software** — Windows, Linux, macOS, embedded
- **Legacy business applications** — Delphi and Turbo Pascal codebases
- **Teaching & algorithms** — classic structured programming

## Good to know

- **Paradigm:** imperative, procedural; OOP in Object Pascal/Delphi
- **Typing:** static, strong
- **Toolchain:** Free Pascal (FPC) / Lazarus — [freepascal.org](https://www.freepascal.org)
- **Known for:** Turbo Pascal, Delphi, structured programming pedagogy

## Links

- [Free Pascal](https://www.freepascal.org) · [Lazarus IDE](https://www.lazarus-ide.org)
