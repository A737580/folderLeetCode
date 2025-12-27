class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        lenNums=len(nums)
        if (lenNums==0):
            return 0

        replaces = 0
        tmp=nums[0]
        
        for i in range(1,lenNums):
            if(tmp==nums[i-replaces]):
                nums.pop(i-replaces)
                replaces+=1
            else:
                tmp = nums[i-replaces]

        return lenNums-replaces
