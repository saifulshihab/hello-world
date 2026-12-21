# C++

General-purpose, statically typed language built on C with zero-cost abstractions, RAII, and generic programming.

## Hello, World!

```cpp
#include <iostream>

int main() {
    std::cout << "Hello, World!" << std::endl;
    return 0;
}
```

**File:** [`hello.cpp`](hello.cpp) · **Run:** `g++ hello.cpp -o hello && ./hello`

## How it works

- `#include <iostream>` brings in the standard stream library, which provides `std::cout`.
- `std::cout` is the standard output stream. `<<` sends values into it, one after another.
- `std::endl` writes a line break and flushes the stream. Writing `'\n'` instead adds the line break without the flush.
- `int main()` is the entry point. `return 0;` is optional in `main` in C++, where reaching the end also means success, but writing it makes the intent clear.
- `g++ hello.cpp -o hello` compiles and links the file into an executable called `hello`.

## What you can build

- **Games & engines** — Unreal Engine, Godot, AAA titles
- **High-performance systems** — trading, simulations, HPC
- **Browsers & runtimes** — Chrome (V8), Firefox, LLVM
- **Desktop, CAD & embedded software** — Qt, Adobe apps, automotive

## Good to know

- **Paradigm:** multi-paradigm (procedural, OOP, generic, functional)
- **Typing:** static, strong (with unsafe escapes)
- **Toolchain:** GCC, Clang, MSVC — [isocpp.org](https://isocpp.org)
- **Known for:** Unreal Engine, Chrome, LLVM/Clang, Adobe Photoshop

## Links

- [isocpp.org](https://isocpp.org) · [cppreference](https://en.cppreference.com/w/cpp)
