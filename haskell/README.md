# Haskell

Statically typed, purely functional language with lazy evaluation and a powerful type system.

## Hello, World!

```haskell
main :: IO ()
main = putStrLn "Hello, World!"
```

**File:** [`hello.hs`](hello.hs) · **Run:** `runghc hello.hs`

## How it works

- `main :: IO ()` is a type signature: `main` is an I/O action that produces no useful value. The `()` type has only one value and stands for "nothing".
- `main = putStrLn "Hello, World!"` defines that action. `putStrLn` prints a string followed by a line break.
- Haskell keeps side effects such as printing inside `IO` actions, which is why `main` has that type.
- `runghc` interprets the file without a separate compile step. `ghc hello.hs` compiles it to an executable.

## What you can build

- **Compilers & language tooling** — GHC, parsers, interpreters
- **Financial & formal-methods software** — typed DSLs, verification, Cardano
- **Web services** — Yesod, Servant, Warp
- **Concurrency & data pipelines** — STM, streaming libraries

## Good to know

- **Paradigm:** purely functional, lazy
- **Typing:** static, strong, inferred (algebraic types, type classes)
- **Toolchain:** GHC / Cabal / Stack — [haskell.org](https://www.haskell.org)
- **Known for:** monads, GHC, QuickCheck-style property testing

## Links

- [haskell.org](https://www.haskell.org) · [Hackage](https://hackage.haskell.org)
