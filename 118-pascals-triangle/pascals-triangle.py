class Solution(object):
    def generate(self, numRows):
        final = []

        for i in range(numRows):
            tem = self.generate_row(i)
            final.append(tem)

        return final    



    def generate_row(self,row):
        ans = 1
        result = []
        result.append(ans)

        for i in range(1,row+1):
            ans = ans * (row-i+1)//i
            result.append(ans)

        return result         
        
