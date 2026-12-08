import operator

operations = {
        "+" : operator.add,
        "-" : operator.sub,            
        "*" : operator.mul,
        "/" : operator.truediv,
    }

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
    #    stack = []
    #
    #    for token in tokens:
    #        if token not in operations:
    #            stack.append(int(token))
    #        else:
    #            operation = operations[token]
    #            num1 = stack.pop()
    #            num2 = stack.pop()
    #            stack.append(int(operation(num2, num1)))
    #
    #    return stack.pop()
        token = tokens.pop()
        if token not in operations:
            return int(token)
        right = self.evalRPN(tokens)   # se come su parte del final
        left = self.evalRPN(tokens)    # lo que queda es el izquierdo
        return int(operations[token](left, right))

