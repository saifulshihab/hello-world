# Scala

Statically typed, multi-paradigm language combining object-oriented and functional programming on the JVM.

## Hello, World!

```scala
object Hello extends App {
  println("Hello, World!")
}
```

**File:** [`Hello.scala`](Hello.scala) · **Run:** `scala Hello.scala`

## How it works

- `object Hello` defines a singleton: a class with exactly one instance, created automatically.
- `extends App` turns the body of the object into the program, so it needs no `main` method.
- `println` prints the text and a line break.
- In Scala 3 the shorter style is `@main def hello() = println("Hello, World!")`.
- `scala Hello.scala` compiles and runs the file. Since Scala 3.5 the `scala` command is Scala CLI, which handles single files like this.

## What you can build

- **Big data processing** — Apache Spark, Flink, Kafka Streams
- **Distributed & backend services** — Akka/Pekko, http4s, Play, ZIO
- **Data engineering pipelines** — large-scale ETL
- **DSLs & type-safe APIs** — expressive type system, givens/implicits

## Good to know

- **Paradigm:** object-oriented + functional, multi-paradigm
- **Typing:** static, strong, inferred
- **Toolchain:** Scala CLI / sbt + JDK — [scala-lang.org](https://www.scala-lang.org)
- **Known for:** Spark, Akka, Play Framework, Twitter/X backend (historically)

## Links

- [scala-lang.org](https://www.scala-lang.org) · [Documentation](https://docs.scala-lang.org)
