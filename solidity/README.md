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
