class Solution(object):
    def subarraySum(self, nums, k):
       prefix_sum = {}
       current = 0
       result = 0

       for i in range(len(nums)):
        current+=nums[i]

        if current == k:
            result+=1

        remainder = current - k

        if remainder in prefix_sum:
            result+= prefix_sum[remainder]

        prefix_sum[current] = prefix_sum.get(current,0) +1

       return result         