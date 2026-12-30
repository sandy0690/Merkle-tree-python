import hashlib

def calculate_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()


def build_merkle_tree(transactions):
    if len(transactions) == 0:
        return None

    current_level = []

    for transaction in transactions:
        current_level.append(calculate_hash(transaction))

    tree_levels = [current_level]

    while len(current_level) > 1:
        next_level = []

        for i in range(0, len(current_level), 2):
            left = current_level[i]

            if i + 1 < len(current_level):
                right = current_level[i + 1]
            else:
                right = left

            parent_hash = calculate_hash(left + right)
            next_level.append(parent_hash)

        current_level = next_level
        tree_levels.append(current_level)

    return current_level[0], tree_levels


def generate_proof(tree_levels, index):
    if not tree_levels or index < 0 or index >= len(tree_levels[0]):
        return None

    proof = []

    for current_level in tree_levels[:-1]:
        if index % 2 == 0:
            if index + 1 < len(current_level):
                sibling = current_level[index + 1]
            else:
                sibling = current_level[index]

            proof.append((sibling, "right"))

        else:
            sibling = current_level[index - 1]
            proof.append((sibling, "left"))

        index = index // 2

    return proof


def verify_proof(transaction, proof, merkle_root):
    if proof is None or merkle_root is None:
        return False

    current_hash = calculate_hash(transaction)

    for sibling, position in proof:
        if position == "right":
            current_hash = calculate_hash(current_hash + sibling)
        else:
            current_hash = calculate_hash(sibling + current_hash)

    return current_hash == merkle_root


# Main transactions
transactions = [
    "A pays B 10 coins",
    "B pays C 5 coins",
    "C pays D 2 coins",
    "D pays A 1 coin"
]

result = build_merkle_tree(transactions)

if result is None:
    print("No transactions available")

else:
    merkle_root, tree_levels = result

    print("Merkle Root:", merkle_root)

    transaction_index = 0
    transaction = transactions[transaction_index]

    proof = generate_proof(tree_levels, transaction_index)

    print("\nMerkle Proof:")
    for sibling, position in proof:
        print(position, ":", sibling)

    print("\nVerification of original transaction:")
    print(verify_proof(transaction, proof, merkle_root))

    fake_transaction = "A pays B 100 coins"

    print("\nVerification of fake transaction:")
    print(verify_proof(fake_transaction, proof, merkle_root))


# Single transaction test
single_transaction = ["A pays B 10 coins"]
single_result = build_merkle_tree(single_transaction)

if single_result is not None:
    single_root, single_levels = single_result
    single_proof = generate_proof(single_levels, 0)

    print("\nSingle Transaction Test:")
    print(verify_proof(single_transaction[0], single_proof, single_root))


# Empty transaction test
empty_transactions = []
empty_result = build_merkle_tree(empty_transactions)

print("\nEmpty Transaction Test:")
print(empty_result)


# Odd number of transactions test
odd_transactions = [
    "A pays B 10 coins",
    "B pays C 5 coins",
    "C pays D 2 coins"
]

odd_result = build_merkle_tree(odd_transactions)

if odd_result is not None:
    odd_root, odd_levels = odd_result
    odd_proof = generate_proof(odd_levels, 2)

    print("\nOdd Transaction Test:")
    print(verify_proof(odd_transactions[2], odd_proof, odd_root))