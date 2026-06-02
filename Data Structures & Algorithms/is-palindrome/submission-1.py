class Solution:
    def isPalindrome(self, s: str) -> bool:
        editted_s = "".join(char for char in s.lower() if char.isalnum())
        # print(s)
        if editted_s == editted_s[::-1]:
            return True
        else:
            return False
        