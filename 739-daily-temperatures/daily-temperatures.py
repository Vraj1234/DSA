class Solution:
    def dailyTemperatures(self, nums: list[int]) -> list[int]:
        stack = []
        res = [0] * len(nums)
        for i in range(len(nums)):
            while stack and nums[i] > nums[stack[-1]]:
                idx = stack.pop()
                res[idx] = i - idx
            stack.append(i)
        return res
        