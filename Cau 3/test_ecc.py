import ecdsa
from ecies import encrypt, decrypt
from ecies.utils import generate_key

sk = ecdsa.SigningKey.generate(curve=ecdsa.SECP256k1)
vk = sk.get_verifying_key()

sk_bytes = sk.to_string()
vk_bytes = vk.to_string("compressed")

# encrypting
plaintext = b"hello world"
ciphertext = encrypt(vk_bytes, plaintext)
print("Encrypted:", ciphertext.hex())

# decrypting
decrypted = decrypt(sk_bytes, ciphertext)
print("Decrypted:", decrypted)
