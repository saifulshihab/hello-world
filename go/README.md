# Go

Statically typed, compiled language from Google designed for simplicity, fast builds, and concurrent services.

## Hello, World!

```go
package main

import "fmt"

func main() {
    fmt.Println("Hello, World!")
}
```

**File:** [`hello.go`](hello.go) · **Run:** `go run hello.go`

## How it works

- `package main` together with `func main()` tells Go to build an executable program rather than a library.
- `import "fmt"` brings in the standard formatting package.
- `fmt.Println` prints its arguments and a line break. Names starting with a capital letter, like `Println`, are exported from their package.
- `go run hello.go` compiles the program to a temporary executable and runs it. `go build hello.go` keeps the executable.

## What you can build

- **Cloud & network services** — Docker, Kubernetes, Terraform
- **APIs & microservices** — `net/http`, gRPC, Gin, Echo
- **CLI tools** — single static binaries, easy cross-compilation
- **DevOps & infrastructure** — Prometheus, etcd, Hugo

## Good to know

- **Paradigm:** imperative, concurrent (goroutines, channels)
- **Typing:** static, strong, inferred
- **Toolchain:** Go toolchain — [go.dev](https://go.dev)
- **Known for:** Docker, Kubernetes, Terraform, Prometheus

## Links

- [go.dev](https://go.dev) · [Documentation](https://go.dev/doc/)
