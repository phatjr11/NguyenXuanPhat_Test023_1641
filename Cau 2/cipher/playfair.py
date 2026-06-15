class PlayFairCipher:
    def create_playfair_matrix(self, key):
        key = key.upper().replace('J', 'I')
        seen = []
        for char in key:
            if char.isalpha() and char not in seen:
                seen.append(char)
        for char in 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
            if char not in seen:
                seen.append(char)
        matrix = [seen[i*5:(i+1)*5] for i in range(5)]
        return matrix

    def _find_position(self, matrix, char):
        for r, row in enumerate(matrix):
            if char in row:
                return r, row.index(char)
        return None

    def _prepare_text(self, text):
        text = text.upper().replace('J', 'I')
        text = ''.join(c for c in text if c.isalpha())
        result = []
        i = 0
        while i < len(text):
            a = text[i]
            if i + 1 < len(text):
                b = text[i + 1]
                if a == b:
                    result.append(a)
                    result.append('X')
                    i += 1
                else:
                    result.append(a)
                    result.append(b)
                    i += 2
            else:
                result.append(a)
                result.append('X')
                i += 1
        return result

    def playfair_encrypt(self, text, matrix):
        pairs = self._prepare_text(text)
        encrypted = ''
        for i in range(0, len(pairs), 2):
            r1, c1 = self._find_position(matrix, pairs[i])
            r2, c2 = self._find_position(matrix, pairs[i+1])
            if r1 == r2:
                encrypted += matrix[r1][(c1+1) % 5]
                encrypted += matrix[r2][(c2+1) % 5]
            elif c1 == c2:
                encrypted += matrix[(r1+1) % 5][c1]
                encrypted += matrix[(r2+1) % 5][c2]
            else:
                encrypted += matrix[r1][c2]
                encrypted += matrix[r2][c1]
        return encrypted

    def playfair_decrypt(self, text, matrix):
        text = text.upper().replace('J', 'I')
        text = ''.join(c for c in text if c.isalpha())
        decrypted = ''
        for i in range(0, len(text), 2):
            r1, c1 = self._find_position(matrix, text[i])
            r2, c2 = self._find_position(matrix, text[i+1])
            if r1 == r2:
                decrypted += matrix[r1][(c1-1) % 5]
                decrypted += matrix[r2][(c2-1) % 5]
            elif c1 == c2:
                decrypted += matrix[(r1-1) % 5][c1]
                decrypted += matrix[(r2-1) % 5][c2]
            else:
                decrypted += matrix[r1][c2]
                decrypted += matrix[r2][c1]
        return decrypted
