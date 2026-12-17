# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        a=[]
        while(head!=None):
            x=head.next
            if(x in a):
                return(True)
            else:
                a.append(x)
            head=head.next
        return(False)

        