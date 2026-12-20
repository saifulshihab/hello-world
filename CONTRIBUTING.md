# Contributing

Thanks for helping grow the collection!

## Adding a new language

1. Create a folder named after the language in kebab-case (e.g. `c-sharp`, `assembly-x86-64`).
2. Add one minimal source file. Use the idiomatic filename if the language requires it (e.g. `Hello.java`, `Program.cs`, `hello.erl`); otherwise `hello.<ext>`.
3. Use only the standard library or built-ins — no package manifests or third-party dependencies.
4. Print or log `Hello, World!` exactly, including capitalization, comma, and exclamation mark. One trailing newline is expected.
5. Add a row to the table in `README.md` with the language, file link, and a copy-pasteable run command.
6. Verify the example runs with a recent version of the toolchain before opening a pull request.

## Improving an existing example

- Keep it simple and idiomatic; the point is the smallest clear "Hello, World!" in that language.
- Fixes for new compiler or interpreter versions are welcome.
- If a run command changes, update the README row as well.

## Style

- Files should be UTF-8 and end with a newline.
- Keep folders to a single source file unless the language genuinely requires more (note that in the README row).
- Do not commit build artifacts, lockfiles, or editor configuration in language folders.

## Commit messages

Short and clear, e.g. `Add Kotlin example` or `Fix Rust example for 2024 edition`.
