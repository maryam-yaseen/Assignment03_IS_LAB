import hashlib
import datetime

# Block class
class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    # Function to calculate hash using SHA-256
    def calculate_hash(self):
        block_string = str(self.index) + str(self.timestamp) + str(self.data) + str(self.previous_hash)
        return hashlib.sha256(block_string.encode()).hexdigest()


# Blockchain class
class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    # First block (Genesis Block)
    def create_genesis_block(self):
        return Block(0, datetime.datetime.now(), "Genesis Block", "0")

    # Get last block
    def get_latest_block(self):
        return self.chain[-1]

    # Add new block
    def add_block(self, data):
        previous_block = self.get_latest_block()
        new_block = Block(len(self.chain), datetime.datetime.now(), data, previous_block.hash)
        self.chain.append(new_block)

    # Display blockchain
    def display_chain(self):
        for block in self.chain:
            print("Index:", block.index)
            print("Timestamp:", block.timestamp)
            print("Data:", block.data)
            print("Previous Hash:", block.previous_hash)
            print("Hash:", block.hash)
            print("-" * 40)
# Create blockchain
my_blockchain = Blockchain()

# Add blocks
my_blockchain.add_block("Block 1 Data")
my_blockchain.add_block("Block 2 Data")
my_blockchain.add_block("Block 3 Data")
my_blockchain.add_block("Block 4 Data")

# Display chain
print("Original Blockchain:")
my_blockchain.display_chain()

 # Modify a block to show effect
print("\nAfter Modifying Block 2 Data:\n")
my_blockchain.chain[2].data = "Hacked Data"
my_blockchain.chain[2].hash = my_blockchain.chain[2].calculate_hash()

my_blockchain.display_chain()