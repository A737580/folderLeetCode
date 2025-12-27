def lengthOfLastWord( s:str):
    """
    :type s: str
    :rtype: int
    """
    lenStr=len(s)
    counter=0
    isStart=None

    for i in range(lenStr-1,-1,-1):
        if(s[i].isalpha()):
            isStart=True
            counter+=1
        elif(isStart==True):
            break
    return counter
print(lengthOfLastWord('  '))