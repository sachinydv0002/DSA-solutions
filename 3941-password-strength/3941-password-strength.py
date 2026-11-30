class Solution(object):
    def passwordStrength(self, password):
        # seen = ""
        # for i in password:
        #     if i in seen:
        #         continue
        #     else:
        #         seen += i
        
        seen = set(password)
        res = 0
        for x in seen:
            if x in "abcdefghijklmnopqrstuvwxyz":
                res += 1
            elif x in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                res += 2
            elif x in "0123456789":
                res += 3
            else:
                res += 5
        
        return res