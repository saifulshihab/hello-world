# Bash

Command shell and scripting language for Unix-like systems.

## Hello, World!

```bash
#!/usr/bin/env bash
echo "Hello, World!"
```

**File:** [`hello.sh`](hello.sh) · **Run:** `bash hello.sh`

## How it works

- `#!/usr/bin/env bash` is the shebang line. If you make the file executable (`chmod +x hello.sh`) and run `./hello.sh`, the system uses it to find Bash. With `bash hello.sh` it is just a comment.
- `echo` is a Bash built-in that prints its arguments followed by a line break.
- The double quotes keep the text together as one argument. The `!` is safe here because history expansion only happens in interactive shells, not in scripts.

## What you can build

- **Shell scripts & automation** — backups, deployments, cron jobs
- **CLI wrappers** — glue code around other tools
- **System administration** — file, process, and user management
- **CI/CD pipelines** — build and release scripts

## Good to know

- **Paradigm:** imperative scripting
- **Typing:** untyped (everything is a string)
- **Toolchain:** GNU Bash — [gnu.org/software/bash](https://www.gnu.org/software/bash/)
- **Known for:** the default login shell on most Linux distributions and macOS (through Catalina)

## Links

- [GNU Bash manual](https://www.gnu.org/software/bash/manual/bash.html)
