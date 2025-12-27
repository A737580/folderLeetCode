def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        oneC=n
        st=1

        while(oneC!=0):
            st+=1
            oneC-=1
        
        return st