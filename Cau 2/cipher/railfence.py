class RailFenceCipher:
    def rail_fence_encrypt(self, text, rails):
        fence = [[] for _ in range(rails)]
        rail = 0
        direction = 1
        for char in text:
            fence[rail].append(char)
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
            rail += direction
        return ''.join(''.join(r) for r in fence)

    def rail_fence_decrypt(self, text, rails):
        n = len(text)
        fence_len = [0] * rails
        rail = 0
        direction = 1
        for i in range(n):
            fence_len[rail] += 1
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
            rail += direction

        # Split text into rails
        fence = []
        idx = 0
        for length in fence_len:
            fence.append(list(text[idx:idx + length]))
            idx += length

        # Read off in zigzag order
        result = []
        rail = 0
        direction = 1
        pointers = [0] * rails
        for i in range(n):
            result.append(fence[rail][pointers[rail]])
            pointers[rail] += 1
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
            rail += direction
        return ''.join(result)
