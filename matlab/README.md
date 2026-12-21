# MATLAB

Proprietary numerical computing environment and matrix-oriented language from MathWorks.

## Hello, World!

```matlab
disp('Hello, World!')
```

**File:** [`hello.m`](hello.m) · **Run:** `matlab -batch "hello"` (Octave: `octave hello.m`)

## How it works

- `disp` displays a value without printing the variable name in front of it.
- Single quotes create a character array. Double quotes create a string object; `disp` prints both the same way.
- With no semicolon at the end, MATLAB would echo the result of an assignment. `disp` prints either way.
- `matlab -batch "hello"` runs the script named `hello` from the current folder without opening the desktop, then exits. GNU Octave runs the same file with `octave hello.m`.

## What you can build

- **Numerical analysis & simulations** — matrices, signal processing, control systems
- **Engineering & research** — aerospace, robotics, image processing
- **Data analysis & visualization** — plotting, statistics, machine learning
- **Model-based design** — Simulink models for embedded systems

## Good to know

- **Paradigm:** imperative, array/matrix-oriented, OOP
- **Typing:** dynamic, weak (with optional class typing)
- **Toolchain:** MATLAB (commercial) or GNU Octave (open source) — [mathworks.com](https://www.mathworks.com/products/matlab.html)
- **Known for:** university engineering courses, Simulink, matrix-first syntax

## Links

- [MathWorks MATLAB](https://www.mathworks.com/products/matlab.html) · [GNU Octave](https://octave.org)
