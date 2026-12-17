class Solution:
    def search(self, arr: list, target):
        left = 0
        right = len(arr) - 1

        while left <= right:
            mid = (left + right) // 2
            elem = arr[mid]
            if elem == target:
                return mid
            elif elem < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1