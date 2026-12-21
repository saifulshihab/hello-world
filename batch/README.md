# Batch

Windows command-line scripting language (batch files) executed by `cmd.exe`.

## Hello, World!

```bat
@echo off
echo Hello, World!
```

**File:** [`hello.bat`](hello.bat) · **Run:** `hello.bat`

## How it works

- `@echo off` stops `cmd.exe` from printing each command before running it. The `@` hides that first line too.
- `echo Hello, World!` prints the rest of the line exactly as written. Quotes are not needed, and if you added them they would be printed as well.
- Typing `hello.bat` (or just `hello`) in Command Prompt runs the file.
- Batch files expect Windows line endings, so this repository stores `.bat` files with CRLF line endings.

## What you can build

- **Windows task automation** — file copies, backups, cleanup scripts
- **Launchers** — starting apps and servers with environment setup
- **Simple installers** — registry tweaks, PATH setup
- **Legacy admin scripts** — desktop and domain maintenance

## Good to know

- **Paradigm:** imperative scripting
- **Typing:** untyped
- **Toolchain:** built into Windows (`cmd.exe`)
- **Known for:** `.bat` / `.cmd` files, `autoexec.bat` history

## Links

- [Windows commands reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
