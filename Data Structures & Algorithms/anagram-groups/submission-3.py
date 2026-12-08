class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for string in strs:
            key = "".join(sorted(string))
            if key not in groups:      # ¿no existe la caja?
                groups[key] = []       # creala y guardala en el diccionario
            groups[key].append(string) # metele la palabra
        return list(groups.values())   # devolvé todas las cajas