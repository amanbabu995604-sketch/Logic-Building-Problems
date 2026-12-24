class Solution:
    def sumOfDigits(self, n):
        total = 0
        while n > 0:
            digit = n % 10
            total += digit
            n //= 10
        return total

obj = Solution()
n = 123456
print(obj.sumOfDigits(n))
            