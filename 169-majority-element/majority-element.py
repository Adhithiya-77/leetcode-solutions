class Solution(object):
    def majorityElement(self, nums):
        ele = None
        count = 0

        for num in nums:
            if count ==0:
                ele = num
                count+=1
            elif ele == num:
                count +=1
            else:
                count-=1
        if ele is not None and nums.count(ele) > len(nums)//2:
            return ele
        return -1                    