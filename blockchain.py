
import hashlib
import time


class Block:
    """
    Block stores:
    - index: position in the chain
    - timestamp: when it was created
    - data: data you want to store
    - previous_hash: the hash of the previous block
    - hash: this block's own hash """

    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        """
        Create a SHA-256 hash of the block's contents.
        Even a small change in data will produce a totally different hash.
        """
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}"
        return hashlib.sha256(block_string.encode("utf-8")).hexdigest()

    def __repr__(self):
        return (
            f"Block(index={self.index}, "
            f"timestamp={self.timestamp}, "
            f"data={self.data!r}, "
            f"previous_hash={self.previous_hash}, "
            f"hash={self.hash})"
        )


class Blockchain:
    def __init__(self):
        # Start the blockchain with the first block (genesis block)
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
       
        return Block(index=0, timestamp=time.time(), data="Genesis Block", previous_hash="0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        """
        Add a new block:
        - previous_hash must be the hash of the latest block
        - then compute the new block's hash
        """
        latest_block = self.get_latest_block()
        new_block = Block(
            index=latest_block.index + 1,
            timestamp=time.time(),
            data=data,
            previous_hash=latest_block.hash,
        )
        self.chain.append(new_block)

    def is_chain_valid(self):
       
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            # Rule 1: hash should be correct
            if current.hash != current.calculate_hash():
                return False

            # Rule 2: link should be correct
            if current.previous_hash != previous.hash:
                return False

        return True


if __name__ == "__main__":
    # Create blockchain
    bc = Blockchain()

    # Add some blocks
    bc.add_block("Nitin paid A 50 coins")
    bc.add_block("A paid B 20 coins")
    bc.add_block("B paid C 10 coins")

    # Print all blocks
    print("=== BLOCKCHAIN ===")
    for block in bc.chain:
        print(block)
        print("-" * 60)

    # Validate chain
    print("Chain valid?", bc.is_chain_valid())

   
