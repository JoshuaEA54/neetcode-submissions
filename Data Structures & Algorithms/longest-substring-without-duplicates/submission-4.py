class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        characters_seen = set()
        left = 0
        best_length = 0

        for right in range(len(s)):
           
            while s[right] in characters_seen:
                characters_seen.remove(s[left])
                left += 1

            characters_seen.add(s[right])
            best_length = max(best_length, len(characters_seen))

        return best_length
            