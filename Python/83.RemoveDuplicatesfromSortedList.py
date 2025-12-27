# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
def deleteDuplicates(head:ListNode):
    """
    :type head: ListNode
    :rtype: ListNode
    """
    res=buffer=head

    while head and head.next:
        head = head.next
        
        if(head.val==buffer.val):
            buffer.next=head.next
        else:
            buffer=head
        
    
    return res










