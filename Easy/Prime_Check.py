class Solution:
    def isPrime(self, n: int) -> bool:
        #code here 
        if n <= 1:
            return False
            
        for i in range(2, n):
            if n % i == 0:
                return False
        return True

obj = Solution()
n = 47
print(obj.isPrime(n))