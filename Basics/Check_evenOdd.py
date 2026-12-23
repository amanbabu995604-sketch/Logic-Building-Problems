# Check even-Odd----->>>

## Method 1
class Solution:
    def isEven (self, n):
        if n % 2 == 0:
            return True  
        else:
            return False
        
obj = Solution()
n = 18
print(obj.isEven(n))

## Method 2
class Solution:
    def isEven (self, n):
        return n % 2 == 0

obj = Solution()
n = 19
print(obj.isEven(n))

    