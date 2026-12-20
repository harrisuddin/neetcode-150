class Solution:
    def evalRPN(self, arr):
        stack = []

        def isOperator(string):
            return string == "/" or string == "+" or string == "*"

        for elem in arr:
            if not isOperator(elem):
                stack.append(elem)
            else:
                num1 = int(stack.pop())
                num2 = int(stack.pop())
                if elem == "+":
                    stack.append(num1 + num2)
                elif elem == "*":
                    stack.append(num1 * num2)
                elif elem == "-":
                    stack.append(num1 - num2)
                else:
                    stack.append(num2 / num1)

        return int(stack[-1])