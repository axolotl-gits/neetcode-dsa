class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        char_count = [0] * 256

        # Count characters in string s
        for char in s:
            char_count[ord(char)] += 1

        # Subtract characters in string t
        for char in t:
            char_count[ord(char)] -= 1

        # Check if all counts are zero
        for count in char_count:
            if count != 0:
                return False

        return True

