from blockchain import Blockchain, Transaction
from coincurve import PrivateKey

my_key = PrivateKey(bytes.fromhex(
    "c57cb09c27a213086ad99fc487ce9cb789b6a6cfb6af3ea62b34fba1615584b0"
))
my_wallet_address = my_key.public_key.format(compressed=False).hex()

    
btacoin = Blockchain()

t1 = Transaction(my_wallet_address, "any", 10)
t1.sign_transaction(my_key)
btacoin.add_transaction(t1)
btacoin.mine_pending_transactions(my_wallet_address)
print(btacoin.get_balance(my_wallet_address))

btacoin.chain[1].transactions[0].amount = 1
print(btacoin.is_chain_valid())
# btacoin.create_transaction(Transaction("address1", "address2", 100))
# btacoin.create_transaction(Transaction("address2", "address1", 50))

# btacoin.mine_pending_transactions("address3")
# print(btacoin.get_balance("address3"))
# btacoin.mine_pending_transactions("address3")
# print(btacoin.get_balance("address3"))



# btacoin = Blockchain()
# btacoin.add_block(Block("21.11.2026", "data1"))
# btacoin.add_block(Block("22.11.2026", "data2"))
# print(btacoin.is_chain_valid())

# btacoin.chain[1].transactions = "data3"
# btacoin.chain[1].hash = btacoin.chain[1].calculate_hash()
# print(btacoin.is_chain_valid())