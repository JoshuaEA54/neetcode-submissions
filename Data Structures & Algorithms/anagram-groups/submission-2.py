from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_lists = []
        anagrams_seen = {}
        
        for string in strs:
            sorted_string = "".join(sorted(string))
            string_index = anagrams_seen.get(sorted_string,None)
            if string_index != None:
                anagram_lists[string_index].append(string)
                continue
            anagrams_seen[sorted_string] = len(anagram_lists)
            anagram_lists.append([string])
            
        return anagram_lists

                
            
            
                