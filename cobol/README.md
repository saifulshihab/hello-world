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
