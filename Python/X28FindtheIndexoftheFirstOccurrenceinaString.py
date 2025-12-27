


def strStr( haystack, needle):
    """
    :type haystack: str
    :type needle: str
    :rtype: int
    """
    isSubstr=False
    
    firstOv=True
    indexNe=-1
    indexOv=-1
    lenNe= len(needle)
    laChar=""
    
    for i in range(len(haystack)):
        indexNe+=1
        if(haystack[i]==needle[indexNe]):
            if(firstOv):
                indexOv=i
                firstOv=False
            if(lenNe==(indexNe+1)):
                isSubstr=True
                break
                
        else:
            for j in range(i-indexNe+1,i+1):
                
            
            
            indexNe=-1
            firstOv=True
            
    return indexOv if isSubstr else -1
          
            



            

print(strStr("mississippi","issip"))