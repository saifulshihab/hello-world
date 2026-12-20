# Assembly (x86-64)

Low-level language of CPU instructions; this example uses NASM syntax for Linux x86-64 with direct syscalls.

## Hello, World!

```asm
section .data
    msg db "Hello, World!", 10
    len equ $ - msg

section .text
    global _start

_start:
    mov rax, 1          ; sys_write
    mov rdi, 1          ; fd 1 = stdout
    mov rsi, msg        ; buffer
    mov rdx, len        ; length
    syscall

    mov rax, 60         ; sys_exit
    xor rdi, rdi        ; status 0
    syscall
```

**File:** [`hello.asm`](hello.asm) · **Run:** `nasm -f elf64 hello.asm && ld hello.o -o hello && ./hello`

## What you can build

- **Operating system kernels & bootloaders**
- **Embedded firmware & device drivers**
- **Performance-critical routines** — hand-tuned loops, SIMD
- **Compilers, debuggers & reverse-engineering tools**

## Good to know

- **Paradigm:** imperative, unstructured (labels and jumps)
- **Typing:** untyped (registers and raw memory)
- **Toolchain:** NASM + ld (Linux x86-64) — [nasm.us](https://www.nasm.us)
- **Known for:** hand-optimized code, exploit development, teaching computer architecture

## Links

- [NASM documentation](https://www.nasm.us/docs.php) · [x86-64 syscall table](https://filippo.io/linux-syscall-table/)
