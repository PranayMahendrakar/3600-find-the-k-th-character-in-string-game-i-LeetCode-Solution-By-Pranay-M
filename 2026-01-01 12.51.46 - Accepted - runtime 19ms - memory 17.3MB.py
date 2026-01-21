class Solution:
    def kthCharacter(self, k: int) -> str:
        word = "a"
        while len(word) < k:
            # Generate next string by shifting each character
            next_part = ""
            for c in word:
                # Shift to next character (wrap z to a)
                next_char = chr((ord(c) - ord('a') + 1) % 26 + ord('a'))
                next_part += next_char
            word = word + next_part
        return word[k - 1]