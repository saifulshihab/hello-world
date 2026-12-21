# C

General-purpose, procedural, statically typed language that underpins operating systems, compilers, and embedded software.

## Hello, World!

```c
#include <stdio.h>

int main(void) {
    puts("Hello, World!");
    return 0;
}
```

**File:** [`hello.c`](hello.c) · **Run:** `gcc hello.c -o hello && ./hello`

## How it works

- `#include <stdio.h>` brings in the declarations for the standard input/output functions, including `puts`.
- `int main(void)` is where every C program starts. `void` means it takes no command-line arguments.
- `puts` writes the string and adds a line break. `printf("Hello, World!\n")` does the same with the line break written out.
- `return 0;` gives the operating system an exit status of 0, meaning success.
- `gcc hello.c -o hello` compiles and links the file into an executable called `hello`.

## What you can build

- **Operating systems & kernels** — Linux, Windows, macOS core
- **Embedded firmware** — microcontrollers, IoT, automotive systems
- **Compilers & runtimes** — language implementations, virtual machines
- **High-performance libraries** — databases, graphics, crypto, networking

## Good to know

- **Paradigm:** procedural
- **Typing:** static, weak
- **Toolchain:** GCC, Clang, MSVC — [gcc.gnu.org](https://gcc.gnu.org)
- **Known for:** Linux, SQLite, Redis, Git, the CPython runtime

## Links

- [GCC](https://gcc.gnu.org) · [C reference (cppreference)](https://en.cppreference.com/w/c)
