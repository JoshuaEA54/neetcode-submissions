from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_lists = []
        anagrams_seen = {}
        counter = 0
        
        for string in strs:
            sorted_string = "".join(sorted(string))
            string_index = anagrams_seen.get(sorted_string,None)
            if string_index != None:
                anagram_lists[string_index].append(string)
                continue
            anagrams_seen[sorted_string] = counter
            counter += 1
            anagram_lists.append([string])
            
                
                
            
            
            

        return anagram_lists

                
            
            
                