# Clojure

Modern Lisp on the JVM emphasizing immutability, functional programming, and concurrency.

## Hello, World!

```clojure
(println "Hello, World!")
```

**File:** [`hello.clj`](hello.clj) · **Run:** `clojure hello.clj`

## How it works

- Clojure code is written as lists. The first item in the parentheses is the function to call and the rest are its arguments.
- `println` prints its arguments separated by spaces and ends with a line break.
- `clojure hello.clj` runs the file on the Java Virtual Machine. Starting the JVM takes a moment, so even this short script is not instant.

## What you can build

- **Backend services & APIs** — Ring, Compojure, Pedestal
- **Data processing** — pipelines over immutable data, ETL work
- **Web apps** — ClojureScript with Reagent / Re-frame
- **Concurrent systems** — software transactional memory, agents, `core.async`

## Good to know

- **Paradigm:** functional, Lisp (homoiconic)
- **Typing:** dynamic, strong
- **Toolchain:** Clojure CLI — [clojure.org](https://clojure.org)
- **Known for:** Lisp heritage, persistent data structures, ClojureScript

## Links

- [Official site](https://clojure.org) · [Getting started](https://clojure.org/guides/getting_started)
