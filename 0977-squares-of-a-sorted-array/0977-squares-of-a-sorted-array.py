class Solution(object):
    def sortedSquares(self, nums):
        # arr = []
        # for i in nums:
        #     x = i*i
        #     arr.append(x)
        # return sorted(arr)

        return sorted([x*x for x in nums])