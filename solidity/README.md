# Solidity

Statically typed, contract-oriented language for writing smart contracts on Ethereum and other EVM-compatible blockchains.

## Hello, World!

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract HelloWorld {
    event Greeting(string message);

    function hello() external {
        emit Greeting("Hello, World!");
    }
}
```

**File:** [`hello.sol`](hello.sol) · **Run:** `solc hello.sol` (emits a `Greeting` event)

## How it works

- Solidity programs are smart contracts that run on Ethereum and compatible blockchains. A contract cannot print, so it emits an event instead, which is recorded in the transaction log.
- `// SPDX-License-Identifier: MIT` states the license. The compiler warns if this line is missing.
- `pragma solidity ^0.8.0;` says which compiler versions the code works with: 0.8.0 and later 0.8 releases.
- `event Greeting(string message);` declares the event, and `emit Greeting("Hello, World!");` records it whenever someone calls `hello()`. `external` means it can be called from outside the contract.
- `solc hello.sol` only compiles and checks the contract. Add `--bin --abi` to see the compiled output. To actually call `hello()`, deploy the contract to a test chain, for example with Remix, Hardhat or Foundry.

## What you can build

- **Smart contracts & tokens** — ERC-20, ERC-721 NFTs, DAOs
- **DeFi protocols** — lending, exchanges, stablecoins
- **On-chain apps (dApps)** — contracts + wallets + front-ends
- **Cross-chain & L2 systems** — bridges, rollups (EVM chains)

## Good to know

- **Paradigm:** contract-oriented, object-oriented
- **Typing:** static, strong
- **Toolchain:** solc, Foundry, Hardhat — [soliditylang.org](https://soliditylang.org)
- **Known for:** Ethereum smart contracts, Uniswap, OpenZeppelin libraries

## Links

- [soliditylang.org](https://soliditylang.org) · [Documentation](https://docs.soliditylang.org)
