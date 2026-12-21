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
