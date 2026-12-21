# F#

Functional-first, statically typed language on .NET with strong type inference and C# interoperability.

## Hello, World!

```fsharp
printfn "Hello, World!"
```

**File:** [`hello.fsx`](hello.fsx) · **Run:** `dotnet fsi hello.fsx`

## How it works

- `printfn` prints formatted text followed by a line break. The format string is checked at compile time, so a placeholder like `%d` given text is a compile error, not a runtime surprise.
- The `.fsx` extension marks an F# script. Scripts need no `main` function or project file.
- `dotnet fsi hello.fsx` runs the script with F# Interactive, which ships with the .NET SDK.

## What you can build

- **Data science & analytics** — F# Interactive, Deedle, FSharp.Data
- **Web & cloud services** — Giraffe, Saturn, Fable (front-end)
- **Financial & quantitative software** — domain modeling, calculations
- **Scripting & automation** — `.fsx` scripts on .NET

## Good to know

- **Paradigm:** functional-first, multi-paradigm (OOP, imperative)
- **Typing:** static, strong, inferred
- **Toolchain:** .NET SDK — [fsharp.org](https://fsharp.org)
- **Known for:** type providers, discriminated unions, Fable

## Links

- [fsharp.org](https://fsharp.org) · [Documentation](https://learn.microsoft.com/dotnet/fsharp/)
