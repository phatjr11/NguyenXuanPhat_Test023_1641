class VigenereCipher:
    def vigenere_encrypt(self, text, key):
        encrypted = ''
        key = key.upper()
        key_index = 0
        for char in text:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                shift = ord(key[key_index % len(key)]) - ord('A')
                encrypted += chr((ord(char) - base + shift) % 26 + base)
                key_index += 1
            else:
                encrypted += char
        return encrypted

    def vigenere_decrypt(self, text, key):
        decrypted = ''
        key = key.upper()
        key_index = 0
        for char in text:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                shift = ord(key[key_index % len(key)]) - ord('A')
                decrypted += chr((ord(char) - base - shift) % 26 + base)
                key_index += 1
            else:
                decrypted += char
        return decrypted
