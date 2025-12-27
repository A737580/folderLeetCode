def addBinary( a, b):
    """
    :type a: str
    :type b: str
    :rtype: str
    """
    iterStr=min(a,b,key=len)
    termStr=max(b,a,key=len)
    answer=''

    lenIter=len(iterStr)
    lenTerm=len(termStr)
    isIncrease=False

    for i in range(-1,-lenIter-1,-1):
        iter=iterStr[i]
        term=termStr[i]
        print(iter)
        if(iter=='0' and term=='0' and not isIncrease):
            answer='0'+answer
            isIncrease=False

        elif(iter=='0' and term=='1' and not isIncrease):
            answer='1'+answer
            isIncrease=False

        elif(iter=='1' and term=='0' and not isIncrease):
            answer='1'+answer
            isIncrease=False

        elif(iter=='1' and term=='1' and not isIncrease):
            answer='0'+answer
            isIncrease=True

        elif(iter=='0' and term=='0' and isIncrease):
            answer='1'+answer
            isIncrease=False

        elif(iter=='0' and term=='1' and isIncrease):
            answer='0'+answer
            isIncrease=True

        elif(iter=='1' and term=='0' and isIncrease):
            answer='0'+answer
            isIncrease=True
        
        else:
            answer='1'+answer
            isIncrease=True         

    for i in  range(-lenIter-1,-lenTerm-1,-1):
        term=termStr[i]
        if( term=='0' and isIncrease):
            answer='1'+answer
            isIncrease=False
        elif( term=='1' and isIncrease):
            answer='0'+answer
            isIncrease=True
        elif( term=='0' and not isIncrease):
            answer='0'+answer
            isIncrease=False
        elif( term=='1' and not isIncrease):
            answer='1'+answer
            isIncrease=False

    if(isIncrease):
        answer='1'+answer
    
    return answer

print(addBinary('100','110010'))

# def addBinary(self, a: str, b: str) -> str:
#     s = []
#     carry = 0
#     i = len(a) - 1
#     j = len(b) - 1

#     while i >= 0 or j >= 0 or carry:
#       if i >= 0:
#         carry += int(a[i])
#         i -= 1
#       if j >= 0:
#         carry += int(b[j])
#         j -= 1
#       s.append(str(carry % 2))
#       carry //= 2

#     return ''.join(reversed(s))
