# Hello World in Every Language

> A growing collection of "Hello, World!" programs across **61 programming languages**.

Each language lives in its own folder and contains a single, dependency-free example that prints or logs `Hello, World!` using only the language's standard library or built-ins.

## Languages

| Language | File | Run |
| --- | --- | --- |
| Ada | [`ada/hello.adb`](ada/hello.adb) | `gnatmake hello.adb && ./hello` |
| AppleScript | [`applescript/hello.applescript`](applescript/hello.applescript) | `osascript hello.applescript` |
| Assembly (x86-64, Linux) | [`assembly-x86-64/hello.asm`](assembly-x86-64/hello.asm) | `nasm -f elf64 hello.asm && ld hello.o -o hello && ./hello` |
| AWK | [`awk/hello.awk`](awk/hello.awk) | `awk -f hello.awk` |
| Bash | [`bash/hello.sh`](bash/hello.sh) | `bash hello.sh` |
| Batch | [`batch/hello.bat`](batch/hello.bat) | `hello.bat` |
| Brainfuck | [`brainfuck/hello.bf`](brainfuck/hello.bf) | run with any Brainfuck interpreter |
| C | [`c/hello.c`](c/hello.c) | `gcc hello.c -o hello && ./hello` |
| C# | [`c-sharp/Program.cs`](c-sharp/Program.cs) | `dotnet run Program.cs` (.NET 10+) or `csc Program.cs && ./Program.exe` |
| C++ | [`cpp/hello.cpp`](cpp/hello.cpp) | `g++ hello.cpp -o hello && ./hello` |
| Clojure | [`clojure/hello.clj`](clojure/hello.clj) | `clojure hello.clj` |
| COBOL | [`cobol/hello.cob`](cobol/hello.cob) | `cobc -x hello.cob && ./hello` |
| CoffeeScript | [`coffeescript/hello.coffee`](coffeescript/hello.coffee) | `coffee hello.coffee` |
| Common Lisp | [`common-lisp/hello.lisp`](common-lisp/hello.lisp) | `sbcl --script hello.lisp` |
| Crystal | [`crystal/hello.cr`](crystal/hello.cr) | `crystal run hello.cr` |
| D | [`d/hello.d`](d/hello.d) | `dmd hello.d && ./hello` |
| Dart | [`dart/hello.dart`](dart/hello.dart) | `dart run hello.dart` |
| Elixir | [`elixir/hello.exs`](elixir/hello.exs) | `elixir hello.exs` |
| Erlang | [`erlang/hello.erl`](erlang/hello.erl) | `erlc hello.erl && erl -noshell -s hello main -s init stop` |
| F# | [`f-sharp/hello.fsx`](f-sharp/hello.fsx) | `dotnet fsi hello.fsx` |
| Forth | [`forth/hello.fs`](forth/hello.fs) | `gforth hello.fs` |
| Fortran | [`fortran/hello.f90`](fortran/hello.f90) | `gfortran hello.f90 -o hello && ./hello` |
| Go | [`go/hello.go`](go/hello.go) | `go run hello.go` |
| Groovy | [`groovy/hello.groovy`](groovy/hello.groovy) | `groovy hello.groovy` |
| Haskell | [`haskell/hello.hs`](haskell/hello.hs) | `runghc hello.hs` |
| Haxe | [`haxe/Hello.hx`](haxe/Hello.hx) | `haxe --run Hello` |
| HTML | [`html/hello.html`](html/hello.html) | open in a browser |
| Java | [`java/Hello.java`](java/Hello.java) | `javac Hello.java && java Hello` |
| JavaScript | [`javascript/hello.js`](javascript/hello.js) | `node hello.js` |
| Julia | [`julia/hello.jl`](julia/hello.jl) | `julia hello.jl` |
| Kotlin | [`kotlin/hello.kt`](kotlin/hello.kt) | `kotlin hello.kt` |
| Lua | [`lua/hello.lua`](lua/hello.lua) | `lua hello.lua` |
| MATLAB | [`matlab/hello.m`](matlab/hello.m) | `matlab -batch "hello"` (Octave: `octave hello.m`) |
| Mojo | [`mojo/hello.mojo`](mojo/hello.mojo) | `mojo hello.mojo` |
| Nim | [`nim/hello.nim`](nim/hello.nim) | `nim r hello.nim` |
| Objective-C | [`objective-c/hello.m`](objective-c/hello.m) | `clang -framework Foundation hello.m -o hello && ./hello` (macOS) |
| OCaml | [`ocaml/hello.ml`](ocaml/hello.ml) | `ocaml hello.ml` |
| Odin | [`odin/hello.odin`](odin/hello.odin) | `odin run hello.odin -file` |
| Pascal | [`pascal/hello.pas`](pascal/hello.pas) | `fpc hello.pas && ./hello` |
| Perl | [`perl/hello.pl`](perl/hello.pl) | `perl hello.pl` |
| PHP | [`php/hello.php`](php/hello.php) | `php hello.php` |
| PowerShell | [`powershell/hello.ps1`](powershell/hello.ps1) | `pwsh hello.ps1` |
| Prolog | [`prolog/hello.pl`](prolog/hello.pl) | `swipl hello.pl` |
| Python | [`python/hello.py`](python/hello.py) | `python hello.py` |
| R | [`r/hello.R`](r/hello.R) | `Rscript hello.R` |
| Racket | [`racket/hello.rkt`](racket/hello.rkt) | `racket hello.rkt` |
| Raku | [`raku/hello.raku`](raku/hello.raku) | `raku hello.raku` |
| Ruby | [`ruby/hello.rb`](ruby/hello.rb) | `ruby hello.rb` |
| Rust | [`rust/hello.rs`](rust/hello.rs) | `rustc hello.rs -o hello && ./hello` |
| Scala | [`scala/Hello.scala`](scala/Hello.scala) | `scala Hello.scala` |
| Scheme | [`scheme/hello.scm`](scheme/hello.scm) | `guile hello.scm` |
| Smalltalk | [`smalltalk/hello.st`](smalltalk/hello.st) | `gst hello.st` |
| Solidity | [`solidity/hello.sol`](solidity/hello.sol) | `solc hello.sol` (emits a `Greeting` event) |
| SQL | [`sql/hello.sql`](sql/hello.sql) | `sqlite3 :memory: < hello.sql` |
| Swift | [`swift/hello.swift`](swift/hello.swift) | `swift hello.swift` |
| Tcl | [`tcl/hello.tcl`](tcl/hello.tcl) | `tclsh hello.tcl` |
| TypeScript | [`typescript/hello.ts`](typescript/hello.ts) | `tsc hello.ts && node hello.js` |
| V | [`v/hello.v`](v/hello.v) | `v run hello.v` |
| Vala | [`vala/hello.vala`](vala/hello.vala) | `valac hello.vala && ./hello` |
| VBScript | [`vbscript/hello.vbs`](vbscript/hello.vbs) | `cscript //nologo hello.vbs` |
| Zig | [`zig/hello.zig`](zig/hello.zig) | `zig run hello.zig` |

## Project layout

```
.
├── README.md
├── CONTRIBUTING.md
├── LICENSE
└── <language>/
    └── hello.<ext>
```

Every language folder holds a single, minimal source file. The filename follows the language's conventions where the toolchain requires it (`Hello.java`, `Program.cs`, `hello.erl`, `Hello.scala`, `Hello.hx`); everything else uses `hello.<ext>`.

## Notes

- Examples target recent, stable versions of each toolchain.
- Run commands assume you are inside the language's folder.
- On Windows, replace `./hello` with `hello.exe` (or `hello`) where applicable.
- A few entries are not strictly general-purpose programming languages (HTML, SQL) or log via a framework mechanism (Solidity events, Objective-C `NSLog`); they are included because they are common "Hello, World!" targets.

## Contributing

Missing your favorite language? Add it! See [CONTRIBUTING.md](CONTRIBUTING.md) for the (short) rules, then open a pull request.

## License

[MIT](LICENSE)
