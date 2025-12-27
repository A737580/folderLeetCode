import random

def longestCommonPrefix( strs):
    """
    :type strs: List[str]
    :rtype: str
    """
    '''
    subString = ""
    rowStr = ""
    print(min(strs,key=len))
    
    for char in min(strs,key=len):
        
        if all([char in s for s in strs]):
            rowStr += char
            
            if all([rowStr in s for s in strs]):
                if len(rowStr)>= len(subString):
                    subString = rowStr
            else:
                rowStr = rowStr[1:]
    return subString
print(longestCommonPrefix(["reflower","flow","flight"]))
'''
    subString = ""
    rowString = ""
    for char in min(strs,key=len):
        rowString += char
        
        if all([rowString in s for s in strs]):
            subString = rowStr
        else:
            return subString
    return subString

print("" == True)

    