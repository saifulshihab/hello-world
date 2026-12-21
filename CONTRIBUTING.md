# Contributing

Thanks for helping grow the collection!

## Adding a new language

1. Create a folder named after the language in kebab-case (e.g. `c-sharp`, `assembly-x86-64`).
2. Add one minimal source file. Use the idiomatic filename if the language requires it (e.g. `Hello.java`, `Program.cs`, `hello.erl`); otherwise `hello.<ext>`.
3. Add a `README.md` to the folder using the standard template (see [`python/README.md`](python/README.md) and [`brainfuck/README.md`](brainfuck/README.md) for an esoteric example). Required headings:
   - `## Hello, World!` — the code, a link to the source file, and the run command (`**File:**` / `**Run:**`)
   - `## How it works` — a short bullet list explaining what each line does and how the run command works
   - `## What you can build` — concrete domains, tools, or projects
   - `## Good to know` — paradigm, typing, toolchain, and what the language is known for
   - `## Links` — official site and documentation
4. Use only the standard library or built-ins — no package manifests or third-party dependencies.
5. Print or log `Hello, World!` exactly, including capitalization, comma, and exclamation mark. One trailing newline is expected.
6. Add a row to the table in `README.md` with the language name linking to `<language>/README.md`, the source file link, and a copy-pasteable run command.
7. Run `python _scripts/check_readmes.py` to validate the README structure and links.
8. Verify the example runs with a recent version of the toolchain before opening a pull request.

## Improving an existing example

- Keep it simple and idiomatic; the point is the smallest clear "Hello, World!" in that language.
- Fixes for new compiler or interpreter versions are welcome.
- If a run command changes, update both the language README and the root README row.

## Style

- Files should be UTF-8 and end with a newline.
- Keep folders to a single source file plus `README.md` unless the language genuinely requires more (note that in the README row).
- Do not commit build artifacts, lockfiles, or editor configuration in language folders.

## Commit messages

Short and clear, e.g. `Add Kotlin example` or `Fix Rust example for 2024 edition`.
