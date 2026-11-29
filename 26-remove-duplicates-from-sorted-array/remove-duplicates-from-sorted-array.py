class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 
        left = 0

        for i in range(0,len(nums)):
            if nums[i] != nums[left]:
                left+=1
                nums[i],nums[left] = nums[left],nums[i]
        return left+1           
        