# AppleScript

Scripting language built into macOS for automating applications and the operating system.

## Hello, World!

```applescript
return "Hello, World!"
```

**File:** [`hello.applescript`](hello.applescript) · **Run:** `osascript hello.applescript`

## How it works

- The whole script is one statement. `return` hands the text back as the script's result.
- `osascript` runs the script and prints its result to the terminal, so the returned text is what you see.
- In Script Editor you would see the same text in the Result pane instead. To show it in a window, use `display dialog "Hello, World!"`.
- AppleScript only runs on macOS.

## What you can build

- **macOS automation** — Finder, Mail, Safari, System Events
- **Workflow scripts** — batch file operations and app scripting
- **GUI scripting** — UI automation, menu and keystroke control
- **Quick utilities** — dialogs, notifications, clipboard tools

## Good to know

- **Paradigm:** procedural, natural-language-like scripting
- **Typing:** dynamic, weak
- **Toolchain:** built into macOS (`osascript`, Script Editor)
- **Known for:** `tell application` syntax, macOS automation

## Links

- [AppleScript Language Guide](https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html)
