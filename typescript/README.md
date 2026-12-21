# TypeScript

Typed superset of JavaScript from Microsoft that compiles to plain JavaScript and scales JS codebases.

## Hello, World!

```ts
const greeting: string = "Hello, World!";
console.log(greeting);
```

**File:** [`hello.ts`](hello.ts) · **Run:** `tsc hello.ts && node hello.js`

## How it works

- `const greeting: string` declares a constant and marks its type as `string`. The compiler checks the type and then removes it from the JavaScript it produces.
- `console.log` prints the value, exactly as in JavaScript.
- `tsc hello.ts` compiles the file to `hello.js`, which `node hello.js` runs.
- Recent Node.js versions can also run `node hello.ts` directly by stripping the type annotations.

## What you can build

- **Large web front-ends** — React, Angular, Vue with static types
- **Backend services** — Node.js, Deno, Bun, NestJS
- **Libraries & SDKs** — typed APIs shipped with `.d.ts` definitions
- **Full-stack apps** — Next.js, Remix, tRPC (end-to-end types)

## Good to know

- **Paradigm:** multi-paradigm (OOP, functional, generic)
- **Typing:** static (optional), structural, erased at runtime
- **Toolchain:** TypeScript compiler + Node.js — [typescriptlang.org](https://www.typescriptlang.org)
- **Known for:** VS Code, Angular, type-safe JavaScript at scale

## Links

- [typescriptlang.org](https://www.typescriptlang.org) · [Documentation](https://www.typescriptlang.org/docs/)
