# Prolog

Logic programming language based on facts, rules, and queries (unification and backtracking).

## Hello, World!

```prolog
:- initialization(main, main).

main :-
    writeln('Hello, World!').
```

**File:** [`hello.pl`](hello.pl) · **Run:** `swipl hello.pl`

## How it works

- A Prolog program is a set of facts and rules. `main :- writeln('Hello, World!').` is a rule: `main` succeeds if printing the text succeeds.
- `writeln` writes a term followed by a line break. Single quotes make the text an atom, Prolog's name-like constant.
- `:- initialization(main, main).` is a directive that runs when the file loads. It calls `main` as the program's entry point and exits when it finishes.
- `swipl hello.pl` loads and runs the file with SWI-Prolog.

## What you can build

- **Expert systems & rule engines** — knowledge representation, decision logic
- **Natural language processing** — grammars (DCGs), parsing
- **Constraint solving & scheduling** — CLP(FD), planning, puzzles
- **Type systems & verification** — research prototypes, symbolic AI

## Good to know

- **Paradigm:** logic, declarative
- **Typing:** dynamic (untyped terms)
- **Toolchain:** SWI-Prolog — [swi-prolog.org](https://www.swi-prolog.org)
- **Known for:** declarative logic, theorem proving, logic-based AI

## Links

- [SWI-Prolog](https://www.swi-prolog.org) · [Documentation](https://www.swi-prolog.org/pldoc/)
