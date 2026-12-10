class Solution:
    def productExceptSelf(self, arr: list[int]) -> list[int]:
        res = [1] * len(arr)

        left_product = 1
        for i in range(len(arr)):
            res[i] *= left_product
            left_product *= arr[i]

        right_product = 1
        for i in range(len(arr) - 1, -1, -1):
            res[i] *= right_product
            right_product *= arr[i]

        return res
        