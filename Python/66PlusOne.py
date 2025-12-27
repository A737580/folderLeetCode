def plusOne( digits:list):
    """
    :type digits: List[int]
    :rtype: List[int]
    """
    lenArray=len(digits)
    isIncriense=False
    digit=0

    if(not digits[-1]==9):
        digits[-1]=digits[-1]+1
        return digits

    for i in range(lenArray-1,-1,-1):
        digit=digits[i]
        if(digit==9):
            digits[i]=0
            isIncriense=True
        else:
            digits[i]=digit+1
            isIncriense=False

        if(not isIncriense):
            break

    if(isIncriense):
        digits.insert(0,1)

    return digits

print(*plusOne([9]))