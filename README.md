# Hello World in Every Language

> A growing collection of "Hello, World!" programs across **61 programming languages**.

Each language lives in its own folder with a single, dependency-free example that prints or logs `Hello, World!` using only the language's standard library or built-ins. Every folder also has a `README.md` covering what you can build in that language, its toolchain, and links to get started.

**Live site:** [saifulshihab.github.io/hello-world](https://saifulshihab.github.io/hello-world/)

## Languages

| Language | File | Run |
| --- | --- | --- |
| [Ada](ada/README.md) | [`ada/hello.adb`](ada/hello.adb) | `gnatmake hello.adb && ./hello` |
| [AppleScript](applescript/README.md) | [`applescript/hello.applescript`](applescript/hello.applescript) | `osascript hello.applescript` |
| [Assembly (x86-64, Linux)](assembly-x86-64/README.md) | [`assembly-x86-64/hello.asm`](assembly-x86-64/hello.asm) | `nasm -f elf64 hello.asm && ld hello.o -o hello && ./hello` |
| [AWK](awk/README.md) | [`awk/hello.awk`](awk/hello.awk) | `awk -f hello.awk` |
| [Bash](bash/README.md) | [`bash/hello.sh`](bash/hello.sh) | `bash hello.sh` |
| [Batch](batch/README.md) | [`batch/hello.bat`](batch/hello.bat) | `hello.bat` |
| [Brainfuck](brainfuck/README.md) | [`brainfuck/hello.bf`](brainfuck/hello.bf) | run with any Brainfuck interpreter |
| [C](c/README.md) | [`c/hello.c`](c/hello.c) | `gcc hello.c -o hello && ./hello` |
| [C#](c-sharp/README.md) | [`c-sharp/Program.cs`](c-sharp/Program.cs) | `dotnet run Program.cs` (.NET 10+) or `csc Program.cs && ./Program.exe` |
| [C++](cpp/README.md) | [`cpp/hello.cpp`](cpp/hello.cpp) | `g++ hello.cpp -o hello && ./hello` |
| [Clojure](clojure/README.md) | [`clojure/hello.clj`](clojure/hello.clj) | `clojure hello.clj` |
| [COBOL](cobol/README.md) | [`cobol/hello.cob`](cobol/hello.cob) | `cobc -x hello.cob && ./hello` |
| [CoffeeScript](coffeescript/README.md) | [`coffeescript/hello.coffee`](coffeescript/hello.coffee) | `coffee hello.coffee` |
| [Common Lisp](common-lisp/README.md) | [`common-lisp/hello.lisp`](common-lisp/hello.lisp) | `sbcl --script hello.lisp` |
| [Crystal](crystal/README.md) | [`crystal/hello.cr`](crystal/hello.cr) | `crystal run hello.cr` |
| [D](d/README.md) | [`d/hello.d`](d/hello.d) | `dmd hello.d && ./hello` |
| [Dart](dart/README.md) | [`dart/hello.dart`](dart/hello.dart) | `dart run hello.dart` |
| [Elixir](elixir/README.md) | [`elixir/hello.exs`](elixir/hello.exs) | `elixir hello.exs` |
| [Erlang](erlang/README.md) | [`erlang/hello.erl`](erlang/hello.erl) | `erlc hello.erl && erl -noshell -s hello main -s init stop` |
| [F#](f-sharp/README.md) | [`f-sharp/hello.fsx`](f-sharp/hello.fsx) | `dotnet fsi hello.fsx` |
| [Forth](forth/README.md) | [`forth/hello.fs`](forth/hello.fs) | `gforth hello.fs` |
| [Fortran](fortran/README.md) | [`fortran/hello.f90`](fortran/hello.f90) | `gfortran hello.f90 -o hello && ./hello` |
| [Go](go/README.md) | [`go/hello.go`](go/hello.go) | `go run hello.go` |
| [Groovy](groovy/README.md) | [`groovy/hello.groovy`](groovy/hello.groovy) | `groovy hello.groovy` |
| [Haskell](haskell/README.md) | [`haskell/hello.hs`](haskell/hello.hs) | `runghc hello.hs` |
| [Haxe](haxe/README.md) | [`haxe/Hello.hx`](haxe/Hello.hx) | `haxe --run Hello` |
| [HTML](html/README.md) | [`html/hello.html`](html/hello.html) | open in a browser |
| [Java](java/README.md) | [`java/Hello.java`](java/Hello.java) | `javac Hello.java && java Hello` |
| [JavaScript](javascript/README.md) | [`javascript/hello.js`](javascript/hello.js) | `node hello.js` |
| [Julia](julia/README.md) | [`julia/hello.jl`](julia/hello.jl) | `julia hello.jl` |
| [Kotlin](kotlin/README.md) | [`kotlin/hello.kt`](kotlin/hello.kt) | `kotlin hello.kt` |
| [Lua](lua/README.md) | [`lua/hello.lua`](lua/hello.lua) | `lua hello.lua` |
| [MATLAB](matlab/README.md) | [`matlab/hello.m`](matlab/hello.m) | `matlab -batch "hello"` (Octave: `octave hello.m`) |
| [Mojo](mojo/README.md) | [`mojo/hello.mojo`](mojo/hello.mojo) | `mojo hello.mojo` |
| [Nim](nim/README.md) | [`nim/hello.nim`](nim/hello.nim) | `nim r hello.nim` |
| [Objective-C](objective-c/README.md) | [`objective-c/hello.m`](objective-c/hello.m) | `clang -framework Foundation hello.m -o hello && ./hello` (macOS) |
| [OCaml](ocaml/README.md) | [`ocaml/hello.ml`](ocaml/hello.ml) | `ocaml hello.ml` |
| [Odin](odin/README.md) | [`odin/hello.odin`](odin/hello.odin) | `odin run hello.odin -file` |
| [Pascal](pascal/README.md) | [`pascal/hello.pas`](pascal/hello.pas) | `fpc hello.pas && ./hello` |
| [Perl](perl/README.md) | [`perl/hello.pl`](perl/hello.pl) | `perl hello.pl` |
| [PHP](php/README.md) | [`php/hello.php`](php/hello.php) | `php hello.php` |
| [PowerShell](powershell/README.md) | [`powershell/hello.ps1`](powershell/hello.ps1) | `pwsh hello.ps1` |
| [Prolog](prolog/README.md) | [`prolog/hello.pl`](prolog/hello.pl) | `swipl hello.pl` |
| [Python](python/README.md) | [`python/hello.py`](python/hello.py) | `python hello.py` |
| [R](r/README.md) | [`r/hello.R`](r/hello.R) | `Rscript hello.R` |
| [Racket](racket/README.md) | [`racket/hello.rkt`](racket/hello.rkt) | `racket hello.rkt` |
| [Raku](raku/README.md) | [`raku/hello.raku`](raku/hello.raku) | `raku hello.raku` |
| [Ruby](ruby/README.md) | [`ruby/hello.rb`](ruby/hello.rb) | `ruby hello.rb` |
| [Rust](rust/README.md) | [`rust/hello.rs`](rust/hello.rs) | `rustc hello.rs -o hello && ./hello` |
| [Scala](scala/README.md) | [`scala/Hello.scala`](scala/Hello.scala) | `scala Hello.scala` |
| [Scheme](scheme/README.md) | [`scheme/hello.scm`](scheme/hello.scm) | `guile hello.scm` |
| [Smalltalk](smalltalk/README.md) | [`smalltalk/hello.st`](smalltalk/hello.st) | `gst hello.st` |
| [Solidity](solidity/README.md) | [`solidity/hello.sol`](solidity/hello.sol) | `solc hello.sol` (emits a `Greeting` event) |
| [SQL](sql/README.md) | [`sql/hello.sql`](sql/hello.sql) | `sqlite3 :memory: < hello.sql` |
| [Swift](swift/README.md) | [`swift/hello.swift`](swift/hello.swift) | `swift hello.swift` |
| [Tcl](tcl/README.md) | [`tcl/hello.tcl`](tcl/hello.tcl) | `tclsh hello.tcl` |
| [TypeScript](typescript/README.md) | [`typescript/hello.ts`](typescript/hello.ts) | `tsc hello.ts && node hello.js` |
| [V](v/README.md) | [`v/hello.v`](v/hello.v) | `v run hello.v` |
| [Vala](vala/README.md) | [`vala/hello.vala`](vala/hello.vala) | `valac hello.vala && ./hello` |
| [VBScript](vbscript/README.md) | [`vbscript/hello.vbs`](vbscript/hello.vbs) | `cscript //nologo hello.vbs` |
| [Zig](zig/README.md) | [`zig/hello.zig`](zig/hello.zig) | `zig run hello.zig` |

## Project layout

```
.
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── _scripts/
│   ├── build_site.py      # generates the GitHub Pages site into _site/
│   └── check_readmes.py   # validates README structure and links
├── _website/
│   ├── assets/            # CSS, JS, favicon, IBM Plex fonts (fonts/OFL.txt), language logos (icons/CREDITS.md)
│   └── templates/         # HTML templates
└── <language>/
    ├── README.md      # how it works, what you can build, toolchain, links
    └── hello.<ext>    # the "Hello, World!" example
```

`_site/` is generated by `python _scripts/build_site.py` (and by the Pages workflow) and is not committed.

Before deploying somewhere else, set `SITE_URL` at the top of `_scripts/build_site.py`: canonical links, `sitemap.xml` and social previews are built from it. To verify the site in Google Search Console with the HTML-tag method, paste the tag's `content` value into `GOOGLE_SITE_VERIFICATION` in the same file.

Every language folder holds a minimal source file plus a `README.md`. The source filename follows the language's conventions where the toolchain requires it (`Hello.java`, `Program.cs`, `hello.erl`, `Hello.scala`, `Hello.hx`); everything else uses `hello.<ext>`.

## Notes

- Examples target recent, stable versions of each toolchain.
- Run commands assume you are inside the language's folder.
- On Windows, replace `./hello` with `hello.exe` (or `hello`) where applicable.
- A few entries are not strictly general-purpose programming languages (HTML, SQL) or log via a framework mechanism (Solidity events, Objective-C `NSLog`); they are included because they are common "Hello, World!" targets.

## Contributing

Missing your favorite language? Add it! See [CONTRIBUTING.md](CONTRIBUTING.md) for the (short) rules, then open a pull request.

## License

[MIT](LICENSE)
