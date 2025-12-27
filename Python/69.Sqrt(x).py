def mySqrt(self, x):
    """
    :type x: int
    :rtype: int
    """
    numIter=0
    oddNumber=1
    sqrtSum=0

    if (x==0):
        return numIter

    numIter+=1
    sqrtSum+=oddNumber

    while(True):
        if(sqrtSum == x):
            return numIter
        elif(sqrtSum > x):
            return numIter-1
        
        numIter+=1
        oddNumber+=2
        sqrtSum+=oddNumber

#слишком медленный алгоритм




