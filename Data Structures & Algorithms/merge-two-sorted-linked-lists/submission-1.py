# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        newNode=ListNode(None)
        temp=newNode
        while(list1!=None and list2!=None):
            if(list1.val<list2.val):
                newNode.next=list1
                list1=list1.next
            else:
                newNode.next=list2
                list2=list2.next
            newNode=newNode.next
        
        if(list1!=None):
            newNode.next=list1
        
        if(list2!=None):
            newNode.next=list2
        
        return(temp.next)
        
        