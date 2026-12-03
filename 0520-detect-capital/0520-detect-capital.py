class Solution(object):
    def detectCapitalUse(self, word):
        # up = 0
        # for x in word:
        #     if x.isupper():
        #         up += 1
        
        # if up == 1 and word[0].isupper():
        #     return True
        # elif up == len(word) or up == 0:
        #     return True
        # else:
        #     return False

        return word.isupper() or word.islower() or word.istitle()