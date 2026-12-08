class Solution(object):
    def minimumAverageDifference(self, nums):
        
        
        total = sum(nums)
        min_diff = float('inf')
        index = 0
        left_sum = 0
        n = len(nums)

        for i in range(n):
            left_sum += nums[i]
            right_sum = total - left_sum
            
            left_avg = left_sum // (i+1)

            right_avg = 0 if i == n-1 else right_sum//(n-i-1)

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                index = i

        return index        


        