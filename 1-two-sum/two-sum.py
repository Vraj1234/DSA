class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        new_nums = [(x,i) for i,x in enumerate(nums)]
        new_nums.sort()
        print(new_nums)
        i,j = 0, len(nums)-1
        while i < j:
            if new_nums[i][0] + new_nums[j][0] == target:
                return [new_nums[i][1],new_nums[j][1]]
            elif new_nums[i][0] + new_nums[j][0] < target:
                i+=1
            else:
                j-=1
        return []