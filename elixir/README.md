# Elixir

Functional, concurrent language built on the Erlang VM (BEAM), designed for scalable and fault-tolerant systems.

## Hello, World!

```elixir
IO.puts("Hello, World!")
```

**File:** [`hello.exs`](hello.exs) · **Run:** `elixir hello.exs`

## How it works

- `IO.puts` calls the `puts` function from the `IO` module, which writes the text and a line break.
- Parentheses are optional, so `IO.puts "Hello, World!"` works too.
- The `.exs` extension marks a script that is compiled in memory and run. Files ending in `.ex` are compiled to bytecode files, usually as part of a project.
- `elixir hello.exs` starts the BEAM, the Erlang virtual machine that Elixir runs on, and runs the script.

## What you can build

- **Realtime & distributed systems** — Phoenix LiveView, WebSockets, presence
- **Web apps & APIs** — Phoenix, Plug
- **Highly concurrent services** — millions of lightweight processes
- **IoT & embedded systems** — Nerves

## Good to know

- **Paradigm:** functional, concurrent (actor model)
- **Typing:** dynamic, strong
- **Toolchain:** Erlang/OTP + Elixir — [elixir-lang.org](https://elixir-lang.org)
- **Known for:** Discord's backend, Phoenix, fault tolerance

## Links

- [elixir-lang.org](https://elixir-lang.org) · [Documentation](https://hexdocs.pm/elixir/)
