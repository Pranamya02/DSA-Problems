class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        l2=[]
        for row in accounts:
            s=0
            for val in row:
                s=s+val
            l2.append(s)
        return max(l2)
        
