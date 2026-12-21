# COBOL

Procedural, business-oriented language from 1959, still running much of the world's banking and insurance infrastructure.

## Hello, World!

```cobol
>>SOURCE FORMAT FREE
IDENTIFICATION DIVISION.
PROGRAM-ID. HELLO-WORLD.
PROCEDURE DIVISION.
    DISPLAY "Hello, World!".
    STOP RUN.
```

**File:** [`hello.cob`](hello.cob) · **Run:** `cobc -x hello.cob && ./hello`

## How it works

- `>>SOURCE FORMAT FREE` lets the code start in any column. Traditional COBOL uses fixed columns inherited from punch cards.
- A COBOL program is split into divisions. `IDENTIFICATION DIVISION` and `PROGRAM-ID` name the program. The environment and data divisions are optional, so this program leaves them out.
- `PROCEDURE DIVISION` holds the statements that run. `DISPLAY` writes the text and a line break.
- `STOP RUN` ends the program. The full stops end each sentence, much like in English.
- `cobc -x` compiles the file with GnuCOBOL into a standalone executable rather than a loadable module.

## What you can build

- **Banking & payments** — core ledgers, card processing, ATMs
- **Insurance & government** — claims, tax, and benefits systems
- **Mainframe batch jobs** — z/OS transaction processing
- **Legacy modernization** — migration and integration projects

## Good to know

- **Paradigm:** procedural, business-oriented
- **Typing:** static (with rich `PICTURE` clauses)
- **Toolchain:** GnuCOBOL — [gnucobol.sourceforge.io](https://gnucobol.sourceforge.io)
- **Known for:** a large share of the world's financial transactions

## Links

- [GnuCOBOL](https://gnucobol.sourceforge.io)
