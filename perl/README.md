# Perl

Dynamic, multi-paradigm language famous for text processing and "there's more than one way to do it".

## Hello, World!

```perl
#!/usr/bin/env perl
use strict;
use warnings;

print "Hello, World!\n";
```

**File:** [`hello.pl`](hello.pl) · **Run:** `perl hello.pl`

## How it works

- `#!/usr/bin/env perl` lets you run the file directly as `./hello.pl` after making it executable.
- `use strict;` makes Perl reject undeclared variables and other risky constructs. `use warnings;` turns on warnings. Neither changes this program, but both are good habits.
- `print` does not add a line break, so the string ends with `\n`. Escapes like `\n` only work inside double quotes.
- `perl hello.pl` runs the file.

## What you can build

- **Text processing & regex** — log parsing, report generation
- **System administration** — legacy Unix automation, CGI-era web
- **Bioinformatics** — BioPerl, sequence processing
- **Quick scripts & one-liners** — glue code and data munging

## Good to know

- **Paradigm:** multi-paradigm (procedural, OOP, functional)
- **Typing:** dynamic, weak
- **Toolchain:** Perl 5 — [perl.org](https://www.perl.org)
- **Known for:** regex superpowers, CPAN, early web/CGI; Perl 6 became Raku

## Links

- [perl.org](https://www.perl.org) · [perldoc](https://perldoc.perl.org)
