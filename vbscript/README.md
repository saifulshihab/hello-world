# VBScript

Legacy Microsoft scripting language (a subset of Visual Basic) run by Windows Script Host; deprecated in modern Windows.

## Hello, World!

```vbscript
WScript.Echo "Hello, World!"
```

**File:** [`hello.vbs`](hello.vbs) · **Run:** `cscript //nologo hello.vbs`

## How it works

- `WScript` is the object that Windows Script Host provides to every script. `Echo` writes its text out.
- With `cscript` the text goes to the console. If you double-click the file, Windows runs it with `wscript` and shows the text in a message box instead.
- `//nologo` hides the Windows Script Host banner that `cscript` would otherwise print first.
- Microsoft has deprecated VBScript and plans to remove it from future Windows versions, so new scripts usually use PowerShell.

## What you can build

- **Legacy Windows automation** — login scripts, admin tasks
- **Classic ASP web pages** — older IIS sites (historical)
- **Simple Windows utilities** — file and registry operations
- **Maintenance of existing enterprise scripts**

## Good to know

- **Paradigm:** procedural, event-driven (COM automation)
- **Typing:** dynamic (`Variant`)
- **Toolchain:** Windows Script Host (`cscript`, `wscript`) — Windows only
- **Known for:** classic ASP, Windows logon scripts, Office-macro-era automation

## Links

- [VBScript on Wikipedia](https://en.wikipedia.org/wiki/VBScript) · [Windows Script Host](https://learn.microsoft.com/windows/win32/win7appqual/windows-script-host)
