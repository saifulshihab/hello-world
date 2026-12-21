# PHP

Dynamically typed, general-purpose scripting language that powers a huge share of the web.

## Hello, World!

```php
<?php
echo "Hello, World!\n";
```

**File:** [`hello.php`](hello.php) · **Run:** `php hello.php`

## How it works

- `<?php` switches the file into PHP mode. Anything outside PHP tags would be printed as it is.
- `echo` outputs the string. `\n` adds a line break and only works inside double quotes.
- The closing `?>` tag is left out on purpose: in files that contain only PHP, omitting it avoids stray whitespace being printed by accident.
- `php hello.php` runs the file with the command-line interpreter. On a web server, the same code would send the text to the browser.

## What you can build

- **Web apps & sites** — WordPress, Laravel, Symfony, Drupal
- **APIs & backends** — REST/JSON services, e-commerce platforms
- **CMS & forums** — WordPress plugins and themes, MediaWiki
- **CLI scripts & tooling** — Composer packages, Laravel Artisan

## Good to know

- **Paradigm:** multi-paradigm (procedural, OOP, functional)
- **Typing:** dynamic, weak (gradual typing in PHP 7+/8+)
- **Toolchain:** PHP + Composer — [php.net](https://www.php.net)
- **Known for:** WordPress, Wikipedia (MediaWiki), Facebook's origins

## Links

- [php.net](https://www.php.net) · [Documentation](https://www.php.net/docs.php)
