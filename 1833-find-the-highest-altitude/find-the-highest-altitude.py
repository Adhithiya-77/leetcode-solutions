class Solution(object):
    def largestAltitude(self, gain):
        prefix = 0
        max_alt = 0
        for i in gain:
            prefix += i
            if prefix > max_alt:
                max_alt = prefix
        return max_alt