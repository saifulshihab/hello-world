# Fortran

Oldest high-level programming language still in wide use (1957), built for numerical and scientific computing.

## Hello, World!

```fortran
program hello
    implicit none
    print '(a)', "Hello, World!"
end program hello
```

**File:** [`hello.f90`](hello.f90) · **Run:** `gfortran hello.f90 -o hello && ./hello`

## How it works

- `program hello` and `end program hello` mark the start and end of the main program.
- `implicit none` turns off Fortran's oldest rule, which types undeclared variables by their first letter. With it, a misspelt variable name is a compile error.
- `print '(a)', "Hello, World!"` prints the text using the format `(a)`, which means "write this character string as it is".
- The shorter `print *, "Hello, World!"` uses list-directed output, which adds a space before the text. That is why this example spells out the format.
- `gfortran hello.f90 -o hello` compiles it. The `.f90` extension tells the compiler to expect modern free-form source.

## What you can build

- **Scientific & numerical computing** — simulations, linear algebra, physics
- **High-performance computing** — MPI/OpenMP supercomputing
- **Weather & climate models** — atmospheric and ocean modeling
- **Engineering & finance** — CFD, structural analysis, quant libraries

## Good to know

- **Paradigm:** procedural, array-oriented; OOP in Fortran 2003+
- **Typing:** static, strong
- **Toolchain:** gfortran (GCC), Intel Fortran, Flang — [gcc.gnu.org/fortran](https://gcc.gnu.org/fortran/)
- **Known for:** BLAS/LAPACK, climate models, long-lived HPC codebases

## Links

- [gfortran](https://gcc.gnu.org/fortran/) · [Fortran-lang](https://fortran-lang.org)
