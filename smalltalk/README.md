# Smalltalk

Pioneering, purely object-oriented, dynamic language where everything is an object and the environment is live.

## Hello, World!

```smalltalk
Transcript show: 'Hello, World!'; cr.
```

**File:** [`hello.st`](hello.st) · **Run:** `gst hello.st`

## How it works

- In Smalltalk everything happens by sending messages to objects. `Transcript` is the object that represents the output window or terminal.
- `show: 'Hello, World!'` sends the `show:` message with the text as its argument.
- The semicolon is a cascade: it sends another message, `cr` (a line break), to the same object, `Transcript`.
- The full stop ends the statement.
- `gst hello.st` runs the file with GNU Smalltalk.

## What you can build

- **Object-oriented research & teaching** — pure OOP, live coding
- **Desktop & business apps** — Pharo/Squeak, Seaside web framework
- **Simulations & prototyping** — rapid iteration in a live image
- **Language design inspiration** — influenced Ruby, Python, Objective-C, Java

## Good to know

- **Paradigm:** pure object-oriented, message passing
- **Typing:** dynamic, strong
- **Toolchain:** Pharo, Squeak, GNU Smalltalk — [pharo.org](https://pharo.org)
- **Known for:** the first GUI (Xerox PARC), MVC pattern, live environments

## Links

- [Pharo](https://pharo.org) · [GNU Smalltalk](https://www.gnu.org/software/smalltalk/)
