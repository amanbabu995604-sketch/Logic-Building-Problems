#2 Sum of Square Numbers

class Solution:
    # Function to calculate the sum of squares of first 'number' natural numbers
    def sumOfSquares(self, number):
        # code here
        sum = 0
        for i in range(0, number+1):
            a = i*i
            sum += a
        return sum

obj = Solution()
number = 10
print(obj.sumOfSquares(number))
        
    