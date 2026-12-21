# Erlang

Functional, concurrent, fault-tolerant language and runtime (BEAM) created at Ericsson for telecom systems.

## Hello, World!

```erlang
-module(hello).
-export([main/0]).

main() ->
    io:format("Hello, World!~n").
```

**File:** [`hello.erl`](hello.erl) · **Run:** `erlc hello.erl && erl -noshell -s hello main -s init stop`

## How it works

- `-module(hello).` names the module. It has to match the file name, `hello.erl`.
- `-export([main/0]).` makes the function `main` with zero arguments callable from outside the module. The number after the slash is the arity: how many arguments the function takes.
- `main() -> ... .` defines the function. The full stop ends the definition.
- `io:format` prints formatted text, and `~n` is the directive for a line break.
- `erlc hello.erl` compiles the module to `hello.beam`. The `erl` command then starts the virtual machine without a shell, calls `hello:main()`, and `-s init stop` shuts it down afterwards.

## What you can build

- **Telecom & messaging** — switches, SMS gateways, chat backends
- **Distributed databases** — Riak, CouchDB, Mnesia
- **Fault-tolerant servers** — supervision trees, hot code upgrades
- **Realtime messaging** — notifications, IoT backends

## Good to know

- **Paradigm:** functional, concurrent (actors)
- **Typing:** dynamic, strong
- **Toolchain:** Erlang/OTP — [erlang.org](https://www.erlang.org)
- **Known for:** WhatsApp, RabbitMQ, Ericsson telecom systems

## Links

- [erlang.org](https://www.erlang.org) · [Documentation](https://www.erlang.org/docs)
