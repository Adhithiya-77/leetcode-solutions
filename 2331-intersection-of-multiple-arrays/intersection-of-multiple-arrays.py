class Solution(object):
    def intersection(self, nums):
       n = len(nums)

       map1 = {}

       for i in nums:
        for j in i:
            if j in map1:
                map1[j] +=1
            else:
                map1[j] = 1

       result = []

       for i in map1:
        if map1[i] == n:
            result.append(i)

       answer = sorted(result)

       return answer             