// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract HelloWorld {
    event Greeting(string message);

    function hello() external {
        emit Greeting("Hello, World!");
    }
}
