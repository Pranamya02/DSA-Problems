class Solution(object):
    def fizzBuzz(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        l2=[]
        for i in range(1,n+1):
            if i%3==0 and i%5==0:
                l2.append("FizzBuzz")
            elif i%3==0:
                l2.append("Fizz")
            elif i%5==0:
                l2.append("Buzz")
            else:
                l2.append(str(i))
        return l2
