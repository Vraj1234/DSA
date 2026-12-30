class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hm = defaultdict()
        for i,x in enumerate(nums):
            if target-x in hm:
                return [i, hm[target-x]]
            else:
                hm[x] = i
        return []