


class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeTwoLists( list1, list2):
    """
    :type list1: Optional[ListNode]
    :type list2: Optional[ListNode]
    :rtype: Optional[ListNode]
    """
    rList=sortredLList = ListNode()
    listRes = []
    list2End= False
    list1End= False
    
    
    while(not list1End):
        listRes.append(list1.val)
        if(list1.next==None):
                list1End=True
        list1.next
        
    while(not list2End):
        listRes.append(list2.val)
        if(list2.next==None):
                list2End=True
        list2=list2.next
    listRes.sort()
    
    lList = len(listRes)
    for i in range(lList):
        sortredLList.val = listRes[i]
        if(lList-1>=i):
            sortredLList.next = ListNode()
            sortredLList = sortredLList.next
    return rList.val

def funcLList():
    rList = ListNode()
    for i in range(10):
        rList.val = i
        if(i<10):
            rList.next = ListNode()
            rList = rList.next
    return rList
print(mergeTwoLists(funcLList(),funcLList()))