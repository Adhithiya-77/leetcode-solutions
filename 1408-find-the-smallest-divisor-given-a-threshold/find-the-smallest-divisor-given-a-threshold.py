import math
class Solution(object):
    def smallestDivisor(self, nums, threshold):
        low = 1
        high = max(nums)

        while low<= high:
            mid = (low+high)//2

            if self.sumbyd(nums,mid) <= threshold:
                high = mid-1
            else:
                low = mid+1
        return low


    def sumbyd(self,nums,div):
        total = 0

        for num in nums:
            total += math.ceil(float(num)/div)    
        return total               

        