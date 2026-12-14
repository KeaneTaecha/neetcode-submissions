import math
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        result = 0
        First = True

        for i, token in enumerate(tokens):
            if token not in "+-*/":
                stack.append(int(token))
            else:
                if token == "+":
                    result = stack[-2] + stack[-1]
                elif token == "-":
                    result = stack[-2] - stack[-1]
                elif token == "*":
                    result = stack[-2] * stack[-1]
                elif token == "/":
                    result = int(stack[-2] / stack[-1])

                stack.pop()
                stack.pop()
                stack.append(result)

        return(stack[0])