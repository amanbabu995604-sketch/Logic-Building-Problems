class Solution:
	def reverseDigits(self, n: int) -> int:
		m = len(str(n))-1
		New_num = 0
		while n > 0:
			digit = n % 10
			num = digit*(10**m)
			New_num += num
			m -= 1
			n //= 10
		return New_num

obj = Solution()
n = 789
print(obj.reverseDigits(n))	