import hashlib
import json
from datetime import datetime
from coincurve import PublicKey


class Transaction:
    def __init__(self, from_address, to_address, amount):
        self.from_address = from_address
        self.to_address = to_address
        self.amount = amount
        self.signature = None

    def calculate_hash(self):
        block_data = {
                    "from_address" : self.from_address,
                    "to_address" : self.to_address,
                    "amount" : self.amount
                }
        encoded_data = json.dumps(
                    block_data,
                    sort_keys=True,
                    separators=(",", ":")
                ).encode("utf-8")
        return hashlib.sha256(encoded_data).hexdigest()

    def sign_transaction(self, signing_key):
        if  signing_key.public_key.format(compressed=False).hex() != self.from_address:
            print("Mistmatched private and public key.")
        hash_t = self.calculate_hash()
        sig = signing_key.sign(bytes.fromhex(hash_t), hasher = None)
        self.signature = sig.hex()

    def is_valid(self):
        if self.from_address == None:
            return True

        if not self.signature or len(self.signature) == 0:
            print("No signature in this transaction.")
            return False

        public_key = PublicKey(bytes.fromhex(self.from_address))

        return public_key.verify(
            bytes.fromhex(self.signature),
            bytes.fromhex(self.calculate_hash()),
            hasher=None
        )
        


class Block:
    def __init__(self, timestamp, transactions, previous_hash = ' '):
        self.timestamp = timestamp
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_data = {
            "timestamp" : self.timestamp,
            "transactions" : [t.__dict__ for t in self.transactions],
            "previous_hash" : self.previous_hash,
            "nonce" : self.nonce
        }

        encoded_data = json.dumps(
            block_data,
            sort_keys=True,
            separators=(",", ":")
        ).encode("utf-8")

        return hashlib.sha256(encoded_data).hexdigest()

    def mine_block(self, difficulty):
        while not self.hash.startswith("0" * difficulty):
            self.nonce += 1
            self.hash = self.calculate_hash()
        print("Block mined with hash:" + self.hash)

    def has_valid_transactions(self):
        for t in self.transactions:
            if not t.is_valid():
                return False
        return True

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.difficutly = 2
        self.pending_transactions = []
        self.mining_rewards = 100

    def create_genesis_block(self):
        return Block("01.01.2026", [Transaction("Aidyn", "Aidyn", 0)], "0")

    def get_latest_block(self):
        return self.chain[-1]

    def mine_pending_transactions(self, mining_reward_address):
        self.pending_transactions.append(Transaction(None, mining_reward_address, self.mining_rewards))
        block = Block(datetime.now().strftime("%d.%m.%Y"), self.pending_transactions, previous_hash=self.chain[-1].hash)
        block.mine_block(self.difficutly)
        print("Block successfully mined!")
        self.chain.append(block)

    def add_transaction(self, transaction):
        if not transaction.from_address or not transaction.to_address:
            print("Transaction must include from and to address")
            return
        if not transaction.is_valid():
            print("Cannot add invalid transaction to chain")
        self.pending_transactions.append(transaction)

    def get_balance(self, address):
        balance = 0
        for block in self.chain:
            for transaction in block.transactions:
                if transaction.from_address == address:
                    balance -= transaction.amount
                if transaction.to_address == address:
                    balance += transaction.amount
        return balance

    def is_chain_valid(self):
        for i in range(1,len(self.chain)):
            cur_block = self.chain[i]
            prev_block = self.chain[i-1]

            if not cur_block.has_valid_transactions():
                return False

            if cur_block.hash != cur_block.calculate_hash():
                return False

            if cur_block.previous_hash != prev_block.hash:
                return False
            
        return True
