import ecdsa, os
from ecies import encrypt as ecies_encrypt, decrypt as ecies_decrypt

if not os.path.exists('cipher/ecc/keys'):
    os.makedirs('cipher/ecc/keys')

class ECCCipher:
    def __init__(self):
        pass
        
    def generate_keys(self):
        sk = ecdsa.SigningKey.generate(curve=ecdsa.SECP256k1)  # Tạo khóa riêng tư với SECP256k1
        vk = sk.get_verifying_key()       # Lấy khóa công khai từ khóa riêng tư
        
        with open('cipher/ecc/keys/privateKey.pem', 'wb') as p:
            p.write(sk.to_pem())
        with open('cipher/ecc/keys/publicKey.pem', 'wb') as p:
            p.write(vk.to_pem())
            
    def load_keys(self):
        with open('cipher/ecc/keys/privateKey.pem', 'rb') as p:
            sk = ecdsa.SigningKey.from_pem(p.read())
        with open('cipher/ecc/keys/publicKey.pem', 'rb') as p:
            vk = ecdsa.VerifyingKey.from_pem(p.read())
        return sk, vk
        
    def sign(self, message, key):
        # Ký dữ liệu bằng khóa riêng tư
        return key.sign(message.encode('ascii'))
        
    def verify(self, message, signature, key):
        _, vk = self.load_keys()
        try:
            return vk.verify(signature, message.encode('ascii'))
        except ecdsa.BadSignatureError:
            return False

    def encrypt(self, message, key):
        vk_bytes = key.to_string("compressed")
        ciphertext = ecies_encrypt(vk_bytes, message.encode('utf-8'))
        return ciphertext

    def decrypt(self, ciphertext, key):
        sk_bytes = key.to_string()
        plaintext = ecies_decrypt(sk_bytes, ciphertext)
        return plaintext.decode('utf-8')
