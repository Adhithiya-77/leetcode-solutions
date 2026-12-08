class Solution(object):
    def getRow(self, rowIndex):
        

        result = [1]
        n = rowIndex
        ans = 1
        for i in range(1,n+1):
            ans = ans * (n-i+1)//i
            
            result.append(ans)

        return result    

       