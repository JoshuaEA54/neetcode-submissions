class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        s_dict = {}
        t_dict = {}

        for letter_s,letter_t in zip(s,t):
            s_dict[letter_s] = s_dict.get(letter_s,0) + 1
            t_dict[letter_t] = t_dict.get(letter_t,0) + 1
        
        if s_dict != t_dict:
            return False
        return True

        