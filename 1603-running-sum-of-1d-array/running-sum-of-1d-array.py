class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        l2=[]
        s=0
        for i in range(len(nums)):
            s=s+nums[i]
            l2.append(s)
        return l2

        