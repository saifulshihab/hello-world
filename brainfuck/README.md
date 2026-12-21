# Brainfuck

Esoteric language with eight single-character commands and a tape of byte cells; Turing-complete by design.

## Hello, World!

```brainfuck
++++++++++[>+++++++>++++++++++>+++>+<<<<-]>++.>+.+++++++..+++.>++++++++++++++.------------.<<+++++++++++++++.>.+++.------.--------.>+.>.
```

**File:** [`hello.bf`](hello.bf) · **Run:** run with any Brainfuck interpreter

## How it works

- Brainfuck has a row of byte cells, a pointer to one of them, and eight commands: `+` and `-` change the current cell, `>` and `<` move the pointer, `[` and `]` loop while the cell is not zero, `.` prints the cell as a character, and `,` reads one byte of input into it.
- `++++++++++[>+++++++>++++++++++>+++>+<<<<-]` sets the first cell to 10, then repeats a loop 10 times that adds 7, 10, 3 and 1 to the next four cells. They end up holding 70, 100, 30 and 10.
- From those values the program nudges each cell to the next character code and prints it: 72 is `H`, 101 is `e`, 44 is the comma, 32 is the space, 87 is `W`, 33 is `!` and 10 is the line break.
- Every other character in a Brainfuck file is ignored, so you can write comments anywhere as long as they avoid the eight commands.

## What you can build

- **Learning & puzzles** — minimal Turing-complete computation
- **Interpreters & compilers** — a classic first project
- **Code golf** — extreme minimalism
- **Not practical software** — it is an esoteric language, not used in production

## Good to know

- **Paradigm:** imperative, unstructured
- **Typing:** untyped (byte cells)
- **Toolchain:** any Brainfuck interpreter
- **Known for:** 8 commands (`><+-.,[]`), code golf, clever compilers

## Links

- [Brainfuck on Esolangs](https://esolangs.org/wiki/Brainfuck)
