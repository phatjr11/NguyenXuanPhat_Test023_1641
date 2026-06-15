class CaesarCipher:
    def encrypt_text(self, text, key):
        encrypted = ''
        for char in text:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                encrypted += chr((ord(char) - base + key) % 26 + base)
            else:
                encrypted += char
        return encrypted

    def decrypt_text(self, text, key):
        return self.encrypt_text(text, -key)
