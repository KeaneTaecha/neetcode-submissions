class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for letter in operations:
            if letter == "+":
                stack.append(int(stack[-1]) + int(stack[-2]))
            elif letter == "C":
                stack.pop()
            elif letter == "D":
                stack.append(int(stack[-1]) * 2)
            else:
                stack.append(int(letter))

        return sum(stack)