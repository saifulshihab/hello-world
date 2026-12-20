# Objective-C

C-based, object-oriented language with Smalltalk-style messaging; the primary language for Apple platforms before Swift.

## Hello, World!

```objc
#import <Foundation/Foundation.h>

int main(void) {
    @autoreleasepool {
        NSLog(@"Hello, World!");
    }
    return 0;
}
```

**File:** [`hello.m`](hello.m) · **Run:** `clang -framework Foundation hello.m -o hello && ./hello` (macOS)

## What you can build

- **macOS & iOS apps** — AppKit, UIKit (legacy and mixed codebases)
- **Apple frameworks & libraries** — Foundation, Core Foundation, Cocoa
- **Audio & graphics tools** — Core Audio, Metal, AudioToolbox
- **Legacy Apple software** — maintaining older apps and libraries

## Good to know

- **Paradigm:** object-oriented (message passing), procedural (C)
- **Typing:** static with dynamic runtime features
- **Toolchain:** Xcode / Clang on macOS — [developer.apple.com](https://developer.apple.com)
- **Known for:** early iOS/macOS apps, Cocoa, NeXTSTEP heritage

## Links

- [Apple Objective-C docs](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html)
