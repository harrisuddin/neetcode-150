class Solution:
    def dailyTemperatures(self, temps) -> list[int]:
        ans = [0] * len(temps)
        stack = []

        for i in range(len(temps) - 1, -1, -1):
            while stack and temps[i] >= temps[stack[-1]]:
                stack.pop()
            if stack:
                ans[i] = stack[-1] - i 
            stack.append(i)

        return ans