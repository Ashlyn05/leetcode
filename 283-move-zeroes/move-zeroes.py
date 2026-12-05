class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        s=0
        for f in range(len(nums)):
            if (nums[f]!=0):
                nums[f],nums[s]=nums[s],nums[f]
                s+=1
                


        