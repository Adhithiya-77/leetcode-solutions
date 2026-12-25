import math
class Solution(object):

  def minEatingSpeed(self, piles, h):
    low = 1
    high = max(piles)
    ans =  high

    while low <= high:
        mid = (low+high)//2

        if self.caneat(piles,h,mid):
            ans = mid
            high = mid-1
        else:
            low = mid + 1

    return ans    

  def caneat(self,piles,h,speed):
    total = 0

    for pile in piles:
        total += math.ceil(float(pile)/speed)  

    return total <= h          
