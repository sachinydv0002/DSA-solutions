class Solution(object):
    def convertToBase7(self, num):
        if num == 0: return "0"
        
        if num < 0: 
            sign = "-"
            num = -num
        else: sign = ""

        ans = ""
        while num > 0:
            ans += str(num % 7)
            num //= 7
        
        return sign + ans[::-1]