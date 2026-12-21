# Kotlin

Statically typed, concise, null-safe language from JetBrains, fully interoperable with Java and the preferred language for Android.

## Hello, World!

```kotlin
fun main() {
    println("Hello, World!")
}
```

**File:** [`hello.kt`](hello.kt) · **Run:** `kotlin hello.kt`

## How it works

- `fun main()` declares the entry point. Kotlin allows functions at the top level of a file, so no class is needed.
- `println` prints the text and a line break. It comes from the standard library, which every Kotlin file imports by default.
- Kotlin compiles to Java Virtual Machine bytecode. To build a standalone file, run `kotlinc hello.kt -include-runtime -d hello.jar`, then `java -jar hello.jar`.

## What you can build

- **Android apps** — the official Android language (Jetpack Compose)
- **Backend services** — Ktor, Spring Boot, microservices
- **Multiplatform apps** — Kotlin Multiplatform (iOS, desktop, web)
- **JVM tooling & scripting** — concise JVM code, Gradle Kotlin DSL

## Good to know

- **Paradigm:** object-oriented + functional
- **Typing:** static, strong, null-safe
- **Toolchain:** Kotlin compiler + JDK — [kotlinlang.org](https://kotlinlang.org)
- **Known for:** Android, IntelliJ IDEA plugins, Kotlin Multiplatform

## Links

- [kotlinlang.org](https://kotlinlang.org) · [Documentation](https://kotlinlang.org/docs/home.html)
