# PowerShell

Cross-platform shell and automation language built on .NET, using objects and pipelines instead of plain text.

## Hello, World!

```powershell
Write-Host "Hello, World!"
```

**File:** [`hello.ps1`](hello.ps1) · **Run:** `pwsh hello.ps1`

## How it works

- PowerShell commands, called cmdlets, follow a `Verb-Noun` naming pattern.
- `Write-Host` writes the text straight to the console.
- `Write-Output "Hello, World!"`, or just the string on its own line, sends the text down the pipeline instead, so another command can capture or redirect it.
- `pwsh` is PowerShell 7, which runs on Windows, macOS and Linux. Windows PowerShell 5.1 runs the same script with `powershell .\hello.ps1`.

## What you can build

- **Windows & cloud administration** — Azure, Active Directory, Microsoft 365
- **Automation & DevOps** — CI/CD scripts, infrastructure tasks
- **Cross-platform CLI tools** — structured objects, cmdlets, modules
- **System reporting** — inventory, compliance, log analysis

## Good to know

- **Paradigm:** imperative, pipeline/object-oriented
- **Typing:** dynamic (with optional classes and typed variables)
- **Toolchain:** PowerShell 7 (`pwsh`) / Windows PowerShell — [Microsoft Learn](https://learn.microsoft.com/powershell/)
- **Known for:** `Get-*` cmdlets, object pipelines, Azure automation

## Links

- [PowerShell documentation](https://learn.microsoft.com/powershell/) · [GitHub](https://github.com/PowerShell/PowerShell)
