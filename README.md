
# Python Blockchain

A simplified blockchain implementation in Python, developed to explore the fundamental concepts behind blockchain technology and cryptocurrency systems.

The project focuses on understanding and implementing the underlying mechanisms from scratch rather than relying on existing blockchain frameworks.

## Features

- Block and transaction representation
- Cryptographic hashing and block linking
- Proof of Work consensus mechanism
- Nonce-based block mining
- Transaction fees and mining rewards
- Blockchain integrity validation
- Wallet and transaction management
- Unit testing with pytest

## Project Structure

The core blockchain implementation is located in the `src/` directory. It contains the fundamental blockchain components and their associated logic, independently of the web application.

## Design

Each block contains transactions and a reference to the hash of the previous block. Mining is performed by finding a nonce that produces a hash satisfying the configured difficulty requirement.

Blockchain validation verifies block integrity and the consistency of links between consecutive blocks.

## Future Development

- Django REST API for interacting with the blockchain
- Angular frontend for visualizing blocks, transactions and wallets
- Simulation of multiple network participants
- Peer-to-peer communication
- Performance and scalability analysis

## Project Scope

This is an educational proof-of-concept implementation. Its primary purpose is to investigate blockchain architecture, cryptographic mechanisms, data integrity and transaction processing.

It is not intended to serve as a production-ready cryptocurrency or distributed financial system.
