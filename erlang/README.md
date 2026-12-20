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
