# Julia

High-level, high-performance dynamic language for numerical and scientific computing with multiple dispatch.

## Hello, World!

```julia
println("Hello, World!")
```

**File:** [`hello.jl`](hello.jl) · **Run:** `julia hello.jl`

## How it works

- `println` prints its arguments followed by a line break. `print` does the same without the line break.
- Julia compiles each function to native code the first time it runs, so a script spends a moment starting up and then runs fast.
- `julia hello.jl` runs the file. Running `julia` alone opens the interactive prompt, where you can type the same line.

## What you can build

- **Scientific computing & simulations** — physics, biology, climate
- **Data science & machine learning** — DataFrames.jl, Flux.jl, JuMP.jl
- **Numerical & HPC work** — near-C speed with easy parallelism and GPU support
- **Plotting & notebooks** — Plots.jl, Makie.jl, Pluto.jl

## Good to know

- **Paradigm:** multiple dispatch, functional, imperative
- **Typing:** dynamic with optional static typing, strong
- **Toolchain:** Julia — [julialang.org](https://julialang.org)
- **Known for:** speed close to C, differential equations (SciML), Celeste.jl astronomy

## Links

- [julialang.org](https://julialang.org) · [Documentation](https://docs.julialang.org)
