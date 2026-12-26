class Solution(object):
    def uniqueOccurrences(self, arr):
        dict1 = {}
        for i in arr:
            dict1[i] = dict1.get(i,0)+1

        seen = set()

        for i in dict1:
            if dict1[i] in seen:
                return False
            
            seen.add(dict1[i])


        return True                
        
        