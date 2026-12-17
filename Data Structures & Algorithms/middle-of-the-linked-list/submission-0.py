# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        temp=head
        n=0

        while(temp!=None):
            temp=temp.next
            n+=1
        n=n//2
        i=0
        while(head!=None):
            if(i==n):
                return(head)
            i+=1
            head=head.next
        
        return(head)

        