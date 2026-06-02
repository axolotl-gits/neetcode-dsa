class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(c.lower() for c in s if c.isalnum())
        l_idx, r_idx = 0, len(s) - 1
        comps = list()
        for _ in range(int(len(s)/2)):
            comps.append(s[l_idx] == s[r_idx])
            l_idx+=1;r_idx-=1;
        return all(comps)

        