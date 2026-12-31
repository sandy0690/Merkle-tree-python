# Merkle-tree-python

This project creates a Merkle Tree using Python and SHA-256 hashing.

## Files

- `merkle_tree.py` - Python code for building the Merkle Tree, generating a Merkle Proof, and verifying it.
- `README.md` - Project information and instructions.

## How it works

1. Each transaction is converted into a SHA-256 hash.
2. Two hashes are joined and hashed to create a parent hash.
3. This continues until one hash remains. This is the **Merkle Root**.
4. A Merkle Proof contains the sibling hashes needed to check a transaction.
5. Verification checks whether the calculated hash matches the Merkle Root.

## Merkle Tree Diagram

The example uses these four transactions:

- A pays B 10 coins
- B pays C 5 coins
- C pays D 2 coins
- D pays A 1 coin

```mermaid
flowchart TD
    ROOT["Merkle Root"]
    H12["Hash 1 + Hash 2"]
    H34["Hash 3 + Hash 4"]
    H1["A pays B 10 coins"]
    H2["B pays C 5 coins"]
    H3["C pays D 2 coins"]
    H4["D pays A 1 coin"]

    ROOT --> H12
    ROOT --> H34
    H12 --> H1
    H12 --> H2
    H34 --> H3
    H34 --> H4
```

## Merkle Proof Demonstration

The code generates a proof for `A pays B 10 coins`.

- The original transaction should return `True`.
- The changed transaction `A pays B 100 coins` should return `False`.

This shows that changing a transaction changes its hash and causes verification to fail.

## How to run

Make sure Python is installed. Open a terminal in this folder and run:

```bash
python merkle_tree.py
```

The program prints the Merkle Root, the Merkle Proof, and the verification results.

## Tests included

The code also checks:

- A single transaction
- An empty transaction list
- An odd number of transactions

## Author

Sandarbh Mishra
