# C#

Modern, statically typed, object-oriented language from Microsoft running on .NET.

## Hello, World!

```csharp
using System;

class Program
{
    static void Main()
    {
        Console.WriteLine("Hello, World!");
    }
}
```

**File:** [`Program.cs`](Program.cs) · **Run:** `dotnet run Program.cs` (.NET 10+) or `csc Program.cs && ./Program.exe`

## How it works

- `using System;` lets you write `Console` instead of the full name `System.Console`.
- C# code lives inside types, so the program is wrapped in a class called `Program`.
- `static void Main()` is the entry point the .NET runtime calls. `static` means it runs without creating a `Program` object first.
- `Console.WriteLine` writes the text followed by a line break.
- Since C# 9 you can skip the class entirely: a file containing only `Console.WriteLine("Hello, World!");` is a complete program.
- `dotnet run Program.cs` builds and runs a single file without a project file (.NET 10 and later). `csc` is the standalone compiler and produces `Program.exe`.

## What you can build

- **Web apps & APIs** — ASP.NET Core
- **Desktop apps** — WPF, WinUI, .NET MAUI (cross-platform)
- **Games** — Unity, Godot (C# scripting)
- **Cloud & enterprise services** — Azure, microservices, background workers

## Good to know

- **Paradigm:** object-oriented, multi-paradigm (functional, generic)
- **Typing:** static, strong
- **Toolchain:** .NET SDK — [dotnet.microsoft.com](https://dotnet.microsoft.com)
- **Known for:** Stack Overflow, Microsoft Teams, Unity scripts

## Links

- [Official site](https://dotnet.microsoft.com/languages/csharp) · [Documentation](https://learn.microsoft.com/dotnet/csharp/)
