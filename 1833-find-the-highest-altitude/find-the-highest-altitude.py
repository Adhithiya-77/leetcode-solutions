class Solution(object):
    def largestAltitude(self, gain):
       result = [0]

       prefix = 0

       for i in gain:
        prefix+=i
        result.append(prefix)

        

       return max(result) 
