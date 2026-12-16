from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        result = 0
        window_letters_seen = defaultdict(int)
        l, r = 0, 0

        while r < len(s):

            window_letters_seen[s[r]] += 1
            window_length = (r - l) + 1

            while window_length - max(window_letters_seen.values()) > k:
                window_letters_seen[s[l]] -= 1
                l += 1
                window_length -= 1
            
            result = max(window_length, result)
            r += 1

        return result




