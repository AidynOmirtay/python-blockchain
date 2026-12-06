from coincurve import PrivateKey

key = PrivateKey()

public_key = key.public_key.format(compressed=False).hex()
private_key = key.to_hex()

print()
print("Private key:", private_key)
print()
print("Public key:", public_key)