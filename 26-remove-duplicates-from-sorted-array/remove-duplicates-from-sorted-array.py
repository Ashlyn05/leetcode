class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        s=0
        for f in range(len(nums)):
            if (nums[f]!=nums[s]):
                s+=1
                nums[f],nums[s]=nums[s],nums[f]
        return s+1
        