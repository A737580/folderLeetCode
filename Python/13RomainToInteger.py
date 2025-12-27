def romanToInt( s):
    """
    :type s: str
    :rtype: int
    """
    subtractDict = {"IV":4, "IX":9, "XL":40, "XC":90,"CD":400, "CM":900}
    romIntDict = {"I":1, "V":5, "X":10, "L":50, "C":100, "D":500, "M":1000}
    rInteger = 0
    countRep = 0
    
    for subtrRoman in subtractDict.keys():
        countRep = len(s)
        s = s.replace(subtrRoman,"")
        countRep = countRep - len(s)
        rInteger += subtractDict[subtrRoman]*(countRep//2) 
    
    for rom in romIntDict.keys():
        countRep = len(s)
        s = s.replace(rom,"")
        countRep = countRep - len(s)
        rInteger += romIntDict[rom]*countRep 
    
    return rInteger

print(romanToInt("XXLL"))
        
    
        