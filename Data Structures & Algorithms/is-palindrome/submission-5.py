class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_clean = "".join(c for c in s if c.isalnum()).lower()
        return s_clean == s_clean[::-1]