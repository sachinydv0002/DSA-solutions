class Solution(object):
    def strongPasswordCheckerII(self, password):

        if len(password) < 8: return False

        lower = False
        upper = False
        digit = False
        special = False

        for i in range(len(password)):
            x = password[i]

            if i > 0 and password[i] == password[i-1]: return False

            if x.islower():
                lower = True
            elif x.isupper():
                upper = True
            elif x.isdigit():
                digit = True
            elif x in "!@#$%^&*()-+":
                special = True
            else: return False

        return lower and upper and digit and special