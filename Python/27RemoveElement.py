# def removeElement( nums, val):
#         k = 0
#         for i in range(len(nums)):
#             if nums[i] != val:
#                 nums[k] = nums[i]
#                 k += 1
#         print(*nums)
#         return k
# print(removeElement([0,1,2,2,3,0,4,2],2))

class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        lenNums = len(nums)
        replaces = 0

        for i in range(lenNums):
            if(nums[i-replaces]==val):
                nums.pop(i-replaces)
                replaces+=1
        return lenNums-replaces