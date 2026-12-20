# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def sortLinkedList(self, head: ListNode) -> ListNode:
        a=[]
        while(head!=None):
            a.append(head.val)
            head=head.next
        
        a=sorted(a)

        new=ListNode(None)
        ans=new

        for i in a:
            new.next=ListNode(i)
            new=new.next
        
        return(ans.next)
