import math
def searchInsert( nums, target):
    """
    :type nums: List[int]
    :type target: int
    :rtype: int
    """
    lenMass=len(nums)

    print(lenMass)
    leftPointer=0
    rightPointer=lenMass-1
    curInd=0
    while(rightPointer>=leftPointer):
        curInd=leftPointer+(rightPointer-leftPointer)//2
        if(nums[curInd]==target):  
            return curInd
        elif(nums[curInd]<target):
            leftPointer = curInd+1
        elif(nums[curInd]>target):
            rightPointer=curInd-1
    
    return leftPointer
print(searchInsert([1,3,5,6,7,8,9,10,12,13,14,15,16,18],0))


