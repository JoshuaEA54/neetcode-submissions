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
            if self.is_close_braket(c):
                if not stack or BRAKETS[stack.pop()] != c:
                    return False
        if stack:
            return False
        
        return True 

    def is_close_braket(self, c: str) -> bool:
        return not c in BRAKETS.keys()
            
    def is_open_braket(self, c: str) -> bool:
        return c in BRAKETS.keys()