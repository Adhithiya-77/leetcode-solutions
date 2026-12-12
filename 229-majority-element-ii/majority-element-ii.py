class Solution(object):
    def majorityElement(self, nums):
       cand1 = cand2 = None

       count1 = count2 = 0

       for num in nums:
        if num == cand1:
            count1+=1
        elif num == cand2:
            count2+=1

        elif count1 == 0:
            cand1 = num
            count1+=1
        elif count2 == 0:
            cand2 = num
            count2+=1
        else:
            count1-=1
            count2-=1

       count = len(nums)//3

       result = []

       for num in [cand1,cand2]:
        if num is not None and nums.count(num) > count:
            result.append(num)
       return result                            