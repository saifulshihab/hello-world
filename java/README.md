# Java

General-purpose, statically typed, object-oriented language running on the JVM; one of the most widely used languages in enterprise software.

## Hello, World!

```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```

**File:** [`Hello.java`](Hello.java) · **Run:** `javac Hello.java && java Hello`

## How it works

- In Java, all code lives in classes. A `public` class has to be in a file with the same name, so `Hello` goes in `Hello.java`.
- `public static void main(String[] args)` is the entry point the Java Virtual Machine looks for. `args` holds any command-line arguments.
- `System.out.println` writes the text to standard output followed by a line break.
- `javac Hello.java` compiles the source to bytecode in `Hello.class`, and `java Hello` runs that class. Since Java 11 you can also run `java Hello.java` to do both in one step.

## What you can build

- **Enterprise backends** — Spring Boot, Jakarta EE, microservices
- **Android apps** — Android SDK (Java and Kotlin)
- **Big data systems** — Hadoop, Spark, Kafka
- **Desktop & embedded software** — JavaFX, trading platforms, smart cards

## Good to know

- **Paradigm:** object-oriented, multi-paradigm
- **Typing:** static, strong
- **Toolchain:** JDK — [oracle.com/java](https://www.oracle.com/java/) or [Adoptium](https://adoptium.net)
- **Known for:** "write once, run anywhere", Android, Minecraft, huge enterprise ecosystem

## Links

- [dev.java](https://dev.java) · [Documentation](https://docs.oracle.com/en/java/)
