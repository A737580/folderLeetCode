def isValid(s):
    """
    :type s: str
    :rtype: bool
    """
#четное число символов, зеркальны относительно центра 

    intReplacement=1
    while intReplacement>0:
        intReplacement=0
        if "()" in s:
            s = s.replace("()",'')
            intReplacement+=1
        elif "{}" in s:
            s = s.replace("{}",'')
            intReplacement+=1
        elif "[]" in s:
            s = s.replace("[]",'')
            intReplacement+=1
            
    return s==""
            
print(isValid("([])"))
       
            
            
            
    
    