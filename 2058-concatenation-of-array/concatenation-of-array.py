class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        l2=[]
        for i in nums:
            l2.append(i)
        for j in nums:
            l2.append(j)
        return l2