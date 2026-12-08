BRAKETS = {
        "(" : ")",
        "[" : "]",
        "{" : "}"
    } 

class Solution:
    
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if self.is_open_braket(c):
                stack.append(c)
            else:
                if not stack or BRAKETS[stack.pop()] != c:
                    return False

        return not stack

    
            
    def is_open_braket(self, c: str) -> bool:
        return c in BRAKETS.keys()