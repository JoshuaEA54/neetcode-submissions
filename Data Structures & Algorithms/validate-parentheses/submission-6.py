BRACKETS = {
        "(" : ")",
        "[" : "]",
        "{" : "}"
    } 

class Solution:
    
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        stack = []
        for c in s:
            if self.is_open_braket(c):
                stack.append(c)
            else:
                if not stack or BRACKETS[stack.pop()] != c:
                    return False

        return not stack

    def is_open_braket(self, c: str) -> bool:
        return c in BRACKETS