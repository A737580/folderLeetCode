def merge( nums1:list[int], m, nums2:list[int], n):
    """
    :type nums1: List[int]
    :type m: int
    :type nums2: List[int]
    :type n: int
    :rtype: None Do not return anything, modify nums1 in-place instead.
    """
    ##mergeSort version
    list1 = [0 for i in range(m)]

    for i in range(m):
        list1[i]=nums1[i]
    m=n=k=0

    while m<len(list1) and n<len(nums2):
        if (list1[m]<=nums2[n]):
            nums1[k]=list1[m]
            m+=1
            print(list1[m])
        else:
            nums1[k]=nums2[n]
            n+=1
            print(nums2[n])
        k+=1
    
    while m<len(list1):
        nums1[k]=list1[m]
        m+=1
        k+=1
        print(list1[m])


    while n<len(nums2):
        nums1[k]=nums2[n]
        n+=1
        k+=1
        print(nums2[n])

    return nums1

print(* merge([1,2,3,0,0,0],3,[2,5,6],3))