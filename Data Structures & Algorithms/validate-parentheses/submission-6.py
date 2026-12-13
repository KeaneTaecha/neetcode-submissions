class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for bracket in s:
            if bracket == "(" or bracket == "[" or bracket == "{":
                stack.append(bracket)
            else:
                if not stack:
                    return False
                elif bracket == ")" and stack[-1] == "(":
                    stack.pop()
                elif bracket == "]" and stack[-1] == "[":
                    stack.pop()
                elif bracket == "}" and stack[-1] == "{":
                    stack.pop()
                else:
                    return False

        if not stack:
            return True
        else:
            return False