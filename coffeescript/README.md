# CoffeeScript

Language that compiles to JavaScript, adding a cleaner syntax inspired by Ruby and Python.

## Hello, World!

```coffeescript
console.log "Hello, World!"
```

**File:** [`hello.coffee`](hello.coffee) · **Run:** `coffee hello.coffee`

## How it works

- CoffeeScript compiles to JavaScript, so `console.log` is the same function you would call in Node.js.
- Parentheses are optional when a call has arguments: `console.log "Hello, World!"` becomes `console.log("Hello, World!");` in the generated JavaScript.
- `coffee hello.coffee` compiles the file in memory and runs it with Node.js. `coffee -c hello.coffee` writes the JavaScript to `hello.js` instead.

## What you can build

- **Web front-ends** — compiles to JavaScript for browsers
- **Node.js tools** — scripts and small servers
- **Rapid prototyping** — concise syntax with less punctuation
- **Legacy web apps** — still found in older Rails/jQuery-era codebases

## Good to know

- **Paradigm:** multi-paradigm (functional, OOP via classes)
- **Typing:** dynamic
- **Toolchain:** CoffeeScript compiler — [coffeescript.org](https://coffeescript.org)
- **Known for:** Dropbox's early web client, Atom editor (historically)

## Links

- [coffeescript.org](https://coffeescript.org)
