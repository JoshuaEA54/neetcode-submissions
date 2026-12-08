class Solution:
    def isPalindrome(self, s: str) -> bool:
       
        s_clean = "".join(c for c in s if c.isalnum()).lower()
        length = len(s_clean)
        j = length - 1

        for i in range(length):
            if i >= j:
                return True
            if s_clean[j] != s_clean[i]:
                return False
            j -= 1
        return True