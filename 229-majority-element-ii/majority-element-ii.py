class Solution(object):
    def majorityElement(self, nums):
        map = {}

        result = set()

        n = len(nums)
        count = n//3

        for i in nums:
            map[i] = map.get(i,0)+1
            if map[i]>count:
                result.add(i)

        return list(result)        