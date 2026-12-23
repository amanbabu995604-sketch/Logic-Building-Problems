class Solution:
    def closestNumber(self, n: int, m: int) -> int:
        # code here
        lower = (n // m)*m
        upper = lower + m
        d1 = abs(n - lower)
        d2 = abs(n - upper)
        if d1 < d2:
            return lower
        elif d2 < d1:
            return upper
        else:
            return lower if abs(lower) > abs(upper) else upper

obj = Solution()
n = -25
m = -6
print(obj.closestNumber(n,m))
                