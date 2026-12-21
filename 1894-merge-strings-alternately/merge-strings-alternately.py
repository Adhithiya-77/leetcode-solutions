class Solution(object):
    def mergeAlternately(self, word1, word2):
        length1 = 0
        length2 = 0

        n = len(word1)
        m = len(word2)

        result =""

        while length1 < n and length2 < m:
            result += word1[length1]
            result += word2[length2]

            length1+=1
            length2+=1

        while length1 < n:
            result+=word1[length1]
            length1+=1
        
        while length2 < m:
            result+=word2[length2]
            length2+=1


        return result






        