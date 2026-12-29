class Solution(object):
    def splitArray(self, nums, k):
        

        low = max(nums)
        high =  sum(nums)
        ans = high 

        while low <= high:
            mid = (low+high)//2

            if self.cansplit(nums,k,mid):
                ans = mid 
                high = mid-1
            else:
                low = mid+1

        return ans

    def cansplit(self,nums,k,sum1):
        sums = 0
        num = 1 
        for i in nums:
            if sums +i > sum1:
                num+=1
                sums = i
                if num > k:
                    return False

            else:
                sums +=i


        return True                

       
