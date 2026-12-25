class Solution:

    def doOverlap(self, l1: list[int], r1: list[int], l2: list[int],
                  r2: list[int]) -> bool:
        
        if (r1[0] < l2[0] or
            r2[0] < l1[0] or
            r1[1] > l2[1] or
            r2[1] > l1[1]):
            return False
        return True

